from __future__ import annotations

import json
from pathlib import Path

from novel_agent.agents import (
    DirectorAgent,
    DrafterAgent,
    EditorAgent,
    LorekeeperAgent,
    PlotterAgent,
)
from novel_agent.context import SceneContextBuilder
from novel_agent.orchestrator import WorkflowState, WorkflowStateMachine
from novel_agent.schemas import BookConfig, Lorebook
from novel_agent.storage import ProjectStore


class NovelWorkflow:
    def __init__(self, base_dir: Path, config: BookConfig):
        self.base_dir = base_dir
        self.config = config
        self.output_dir = self.base_dir / "outputs" / self.config.book_id
        self.store = ProjectStore(self.output_dir)
        self.state_machine = WorkflowStateMachine(self.store)
        self.director = DirectorAgent()
        self.lorekeeper = LorekeeperAgent()
        self.plotter = PlotterAgent()
        self.drafter = DrafterAgent()
        self.editor = EditorAgent()
        self.context_builder = SceneContextBuilder()

    def run(self) -> None:
        lorebook = self.lorekeeper.initialize_lorebook(self.config)
        self.store.save_lorebook(lorebook)
        self.state_machine.move_to(WorkflowState.SERIES_OUTLINE_READY, "lorebook initialized")

        chapter_outlines = self.plotter.create_chapter_outlines(self.config)
        self.store.save_chapter_outlines(chapter_outlines)
        self.state_machine.move_to(WorkflowState.CHAPTER_OUTLINE_READY, "chapter outlines created")

        all_beats = []
        summaries = self.store.load_summaries()
        recent_text = ""

        for chapter_outline in chapter_outlines:
            chapter_beats = self.plotter.create_scene_beats(self.config, chapter_outline)
            all_beats.extend(chapter_beats)

            for beat in chapter_beats:
                self.state_machine.move_to(WorkflowState.SCENE_BEAT_READY, f"{beat.scene_id} beat created")
                draft, review = self._run_scene_loop(lorebook, beat, summaries, recent_text)
                self.store.save_scene_draft(draft)
                self.store.save_review(review)

                if review.decision == "REJECT":
                    self.state_machine.move_to(
                        WorkflowState.HUMAN_REVIEW_REQUIRED,
                        f"{beat.scene_id} rejected after max revisions",
                    )
                    raise RuntimeError(f"Scene {beat.scene_id} requires human review")

                self.state_machine.move_to(WorkflowState.SCENE_REVIEW_PASSED, f"{beat.scene_id} passed review")
                lorebook = self.lorekeeper.update_from_scene(lorebook, beat, draft.text)
                self.store.save_lorebook(lorebook)
                self.state_machine.move_to(WorkflowState.LOREBOOK_UPDATED, f"{beat.scene_id} lorebook updated")

                summary = self.plotter.build_summary(beat.scene_id, beat)
                summaries.append(summary)
                self.store.save_summaries(summaries)
                recent_text = draft.text

            self.state_machine.move_to(
                WorkflowState.CHAPTER_COMPLETED,
                f"{chapter_outline.chapter_id} completed",
            )

        self.store.save_scene_beats(all_beats)
        self.state_machine.move_to(WorkflowState.BOOK_COMPLETED, "book workflow completed")

    def _run_scene_loop(
        self,
        lorebook: Lorebook,
        beat,
        summaries: list[dict],
        recent_text: str,
    ):
        revision = 1
        review_hints: list[str] = []

        while True:
            context = self.context_builder.build(lorebook, beat, summaries, recent_text)
            draft = self.drafter.draft_scene(
                beat=beat,
                context=context,
                revision=revision,
                review_hints=review_hints,
            )
            self.state_machine.move_to(
                WorkflowState.SCENE_DRAFTED,
                f"{beat.scene_id} drafted revision {revision}",
            )

            review = self.editor.review(beat, draft)
            if review.decision == "PASS":
                return draft, review

            self.state_machine.move_to(
                WorkflowState.SCENE_REVIEW_REJECTED,
                f"{beat.scene_id} rejected revision {revision}",
            )

            if self.director.should_escalate(review, revision):
                return draft, review

            review_hints = [issue.suggestion for issue in review.issues]
            revision += 1

    @classmethod
    def from_config_file(cls, base_dir: Path, config_path: Path) -> "NovelWorkflow":
        with config_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return cls(base_dir=base_dir, config=BookConfig.from_dict(data))
