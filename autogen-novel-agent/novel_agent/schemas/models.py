from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, UTC
from typing import Any


def utc_now() -> str:
    return datetime.now(UTC).isoformat()


@dataclass
class CharacterSheet:
    id: str
    name: str
    appearance: str
    personality: list[str]
    speech_style: str
    motivation: str
    location: str
    inventory: list[str]
    status: list[str]


@dataclass
class LocationEntry:
    id: str
    name: str
    description: str


@dataclass
class Lorebook:
    characters: dict[str, CharacterSheet] = field(default_factory=dict)
    world_rules: list[str] = field(default_factory=list)
    locations: dict[str, LocationEntry] = field(default_factory=dict)
    items: dict[str, dict[str, Any]] = field(default_factory=dict)
    plot_facts: list[str] = field(default_factory=list)
    glossary: dict[str, str] = field(default_factory=dict)
    relationships: list[dict[str, Any]] = field(default_factory=list)
    timeline: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "characters": {key: asdict(value) for key, value in self.characters.items()},
            "world_rules": self.world_rules,
            "locations": {key: asdict(value) for key, value in self.locations.items()},
            "items": self.items,
            "plot_facts": self.plot_facts,
            "glossary": self.glossary,
            "relationships": self.relationships,
            "timeline": self.timeline,
        }


@dataclass
class ChapterOutline:
    chapter_id: str
    chapter_number: int
    title: str
    continuity_anchor: str
    goal: str
    hook: str
    summary: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class Beat:
    chapter_id: str
    scene_id: str
    continuity_anchor: str
    characters: list[str]
    core_conflict: str
    scene_result: str
    pov: str
    target_words: int

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class SceneDraft:
    scene_id: str
    chapter_id: str
    status: str
    word_count: int
    text: str
    revision: int = 1

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ReviewIssue:
    type: str
    severity: str
    message: str
    suggestion: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ReviewResult:
    scene_id: str
    decision: str
    issues: list[ReviewIssue] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "scene_id": self.scene_id,
            "decision": self.decision,
            "issues": [issue.to_dict() for issue in self.issues],
        }


@dataclass
class StateRecord:
    state: str
    detail: str
    created_at: str = field(default_factory=utc_now)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class BookConfig:
    book_id: str
    title: str
    genre: str
    target_style: str
    volumes: int
    chapters: int
    scenes_per_chapter: int
    premise: str
    characters: list[CharacterSheet]
    world_rules: list[str]
    locations: list[LocationEntry]
    plot_facts: list[str]

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "BookConfig":
        return cls(
            book_id=data["book_id"],
            title=data["title"],
            genre=data["genre"],
            target_style=data["target_style"],
            volumes=data["volumes"],
            chapters=data["chapters"],
            scenes_per_chapter=data["scenes_per_chapter"],
            premise=data["premise"],
            characters=[CharacterSheet(**item) for item in data["characters"]],
            world_rules=data["world_rules"],
            locations=[LocationEntry(**item) for item in data["locations"]],
            plot_facts=data["plot_facts"],
        )
