from __future__ import annotations

from enum import StrEnum

from novel_agent.schemas import StateRecord
from novel_agent.storage import ProjectStore


class WorkflowState(StrEnum):
    INIT = "INIT"
    SERIES_OUTLINE_READY = "SERIES_OUTLINE_READY"
    CHAPTER_OUTLINE_READY = "CHAPTER_OUTLINE_READY"
    SCENE_BEAT_READY = "SCENE_BEAT_READY"
    SCENE_DRAFTED = "SCENE_DRAFTED"
    SCENE_REVIEW_REJECTED = "SCENE_REVIEW_REJECTED"
    SCENE_REVIEW_PASSED = "SCENE_REVIEW_PASSED"
    LOREBOOK_UPDATED = "LOREBOOK_UPDATED"
    CHAPTER_COMPLETED = "CHAPTER_COMPLETED"
    BOOK_COMPLETED = "BOOK_COMPLETED"
    HUMAN_REVIEW_REQUIRED = "HUMAN_REVIEW_REQUIRED"


class WorkflowStateMachine:
    def __init__(self, store: ProjectStore):
        self.store = store
        self.current_state = WorkflowState.INIT
        self._record(self.current_state, "workflow initialized")

    def move_to(self, state: WorkflowState, detail: str) -> None:
        self.current_state = state
        self._record(state, detail)

    def _record(self, state: WorkflowState, detail: str) -> None:
        self.store.append_state(StateRecord(state=state.value, detail=detail))
