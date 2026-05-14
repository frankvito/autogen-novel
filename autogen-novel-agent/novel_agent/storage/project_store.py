from __future__ import annotations

from pathlib import Path
from typing import Any

from novel_agent.schemas import Beat, ChapterOutline, Lorebook, ReviewResult, SceneDraft, StateRecord

from .json_store import JsonStore


class ProjectStore:
    def __init__(self, root_dir: Path):
        self.root_dir = root_dir
        self.root_dir.mkdir(parents=True, exist_ok=True)
        self.scenes_dir = self.root_dir / "scenes"
        self.reviews_dir = self.root_dir / "reviews"
        self.scenes_dir.mkdir(exist_ok=True)
        self.reviews_dir.mkdir(exist_ok=True)

        self.lorebook_store = JsonStore(self.root_dir / "lorebook.json")
        self.chapter_outline_store = JsonStore(self.root_dir / "chapter_outlines.json")
        self.scene_beat_store = JsonStore(self.root_dir / "scene_beats.json")
        self.summary_store = JsonStore(self.root_dir / "summaries.json")
        self.state_store = JsonStore(self.root_dir / "state_log.json")

    def save_lorebook(self, lorebook: Lorebook) -> None:
        self.lorebook_store.save(lorebook.to_dict())

    def load_lorebook(self) -> dict[str, Any] | None:
        return self.lorebook_store.load(default=None)

    def save_chapter_outlines(self, outlines: list[ChapterOutline]) -> None:
        self.chapter_outline_store.save([outline.to_dict() for outline in outlines])

    def save_scene_beats(self, beats: list[Beat]) -> None:
        self.scene_beat_store.save([beat.to_dict() for beat in beats])

    def save_scene_draft(self, draft: SceneDraft) -> None:
        JsonStore(self.scenes_dir / f"{draft.scene_id}.json").save(draft.to_dict())

    def save_review(self, review: ReviewResult) -> None:
        JsonStore(self.reviews_dir / f"{review.scene_id}.json").save(review.to_dict())

    def load_summaries(self) -> list[dict[str, Any]]:
        return self.summary_store.load(default=[])

    def save_summaries(self, summaries: list[dict[str, Any]]) -> None:
        self.summary_store.save(summaries)

    def append_state(self, record: StateRecord) -> None:
        records = self.state_store.load(default=[])
        records.append(record.to_dict())
        self.state_store.save(records)
