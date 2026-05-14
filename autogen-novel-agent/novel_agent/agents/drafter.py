from __future__ import annotations

from novel_agent.context import ContextBundle
from novel_agent.schemas import Beat, SceneDraft


class DrafterAgent:
    def draft_scene(
        self,
        beat: Beat,
        context: ContextBundle,
        revision: int = 1,
        review_hints: list[str] | None = None,
    ) -> SceneDraft:
        hints = review_hints or []
        hint_text = ""
        if hints:
            hint_text = " ".join(hints) + " "

        paragraphs = [
            f"{beat.continuity_anchor} 夜色压在青石城西街的屋檐上，李明把左臂压在身侧，尽量让步子看起来与常人无异。",
            f"他没有急着回头，只借着街边半掩的铺门和积水里的反光观察四周。{beat.core_conflict}",
            "街面很静，真正让人不安的不是声音，而是过分整齐的安静。守夜人敲过更后，远处甲片摩擦的细响比平时更密，说明临近城门一带已经加派了人手。",
            "李明把呼吸放缓，先让疼痛沉到底，再把注意力一点点提起来。伤口牵扯时，他反而更能确认自己还在场内，还没有被逼到只能赌命的地步。",
            f"{hint_text}他按着既定打算行事，没有偏离眼下这一步该完成的目标。对他来说，判断局势比逞强更重要，任何多余动作都可能让藏在暗处的人提前收网。",
            f"很快，他从几处细节里拼出了结论：{beat.scene_result} 这个判断来得并不突然，却像一枚冷钉子钉进心里，把他今晚剩下的选择都压窄了。",
            "李明没有停留太久。他记下街口灯笼的位置、巡逻转向的节奏，以及附近还能作为退路的小巷，然后才继续往更暗的地方走。",
            "他知道自己接下来必须更谨慎。青石城不是避风港，只是把追杀从荒地拖进了更复杂、更拥挤，也更容易失手的棋盘。"
        ]
        _ = context
        text = "\n\n".join(paragraphs)
        word_count = len(text)
        return SceneDraft(
            scene_id=beat.scene_id,
            chapter_id=beat.chapter_id,
            status="draft",
            word_count=word_count,
            text=text,
            revision=revision,
        )
