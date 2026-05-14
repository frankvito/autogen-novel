from __future__ import annotations

from novel_agent.schemas import Beat, BookConfig, Lorebook


class LorekeeperAgent:
    def initialize_lorebook(self, config: BookConfig) -> Lorebook:
        lorebook = Lorebook()
        for character in config.characters:
            lorebook.characters[character.id] = character
        for location in config.locations:
            lorebook.locations[location.id] = location
        lorebook.world_rules = list(config.world_rules)
        lorebook.plot_facts = list(config.plot_facts)
        lorebook.timeline = list(config.plot_facts)
        return lorebook

    def answer_query(self, lorebook: Lorebook, query: str) -> dict[str, str]:
        normalized = query.strip()
        for sheet in lorebook.characters.values():
            if sheet.name in normalized and "状态" in normalized:
                return {
                    "query": query,
                    "result": ",".join(sheet.status),
                    "source": f"characters.{sheet.id}.status",
                    "confidence": "high",
                }
        return {
            "query": query,
            "result": "查无此设定",
            "source": "none",
            "confidence": "low",
        }

    def update_from_scene(self, lorebook: Lorebook, beat: Beat, scene_text: str) -> Lorebook:
        event = beat.scene_result
        if event not in lorebook.plot_facts:
            lorebook.plot_facts.append(event)
            lorebook.timeline.append(event)

        for sheet in lorebook.characters.values():
            if sheet.name in beat.characters and beat.scene_result not in sheet.status:
                if "得知" in beat.scene_result:
                    continue
                if "受伤" in beat.scene_result and "受伤" not in ",".join(sheet.status):
                    sheet.status.append("受伤")
        return lorebook
