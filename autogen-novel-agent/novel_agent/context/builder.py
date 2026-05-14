from __future__ import annotations

from dataclasses import dataclass

from novel_agent.schemas import Beat, Lorebook


def _truncate(text: str, limit: int) -> str:
    return text if len(text) <= limit else text[: limit - 3] + "..."


@dataclass
class ContextBundle:
    global_context: str
    summary_context: str
    recent_context: str

    def render(self) -> str:
        return (
            "[GLOBAL]\n"
            f"{self.global_context}\n\n"
            "[SUMMARY]\n"
            f"{self.summary_context}\n\n"
            "[RECENT]\n"
            f"{self.recent_context}"
        )


class SceneContextBuilder:
    def __init__(
        self,
        max_global_chars: int = 1200,
        max_summary_chars: int = 1000,
        max_recent_chars: int = 3000,
    ):
        self.max_global_chars = max_global_chars
        self.max_summary_chars = max_summary_chars
        self.max_recent_chars = max_recent_chars

    def build(
        self,
        lorebook: Lorebook,
        beat: Beat,
        summaries: list[dict],
        recent_text: str,
    ) -> ContextBundle:
        active_characters = []
        for character_name in beat.characters:
            for sheet in lorebook.characters.values():
                if sheet.name == character_name:
                    active_characters.append(
                        f"{sheet.name}: 动机={sheet.motivation}; 位置={sheet.location}; 状态={','.join(sheet.status)}"
                    )

        global_parts = [
            "世界规则:",
            *[f"- {rule}" for rule in lorebook.world_rules],
            "当前场景相关角色:",
            *[f"- {item}" for item in active_characters],
            "不可推翻事实:",
            *[f"- {fact}" for fact in lorebook.plot_facts[-5:]],
        ]
        summary_parts = []
        for item in summaries[-5:]:
            summary_parts.append(
                f"{item['scene_id']}: {item['summary']} 当前目标={item['arc_goal']}"
            )

        return ContextBundle(
            global_context=_truncate("\n".join(global_parts), self.max_global_chars),
            summary_context=_truncate("\n".join(summary_parts) or "故事刚开始。", self.max_summary_chars),
            recent_context=_truncate(recent_text or "无最近文段，这是新场景。", self.max_recent_chars),
        )
