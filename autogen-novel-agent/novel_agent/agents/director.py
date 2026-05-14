from __future__ import annotations

from novel_agent.schemas import ReviewResult


class DirectorAgent:
    def __init__(self, rewrite_limit: int = 3):
        self.rewrite_limit = rewrite_limit

    def should_retry(self, review: ReviewResult, revision: int) -> bool:
        return review.decision == "REJECT" and revision < self.rewrite_limit

    def should_escalate(self, review: ReviewResult, revision: int) -> bool:
        return review.decision == "REJECT" and revision >= self.rewrite_limit
