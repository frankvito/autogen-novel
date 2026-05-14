from __future__ import annotations

from novel_agent.schemas import Beat, BookConfig, ChapterOutline


class PlotterAgent:
    def create_chapter_outlines(self, config: BookConfig) -> list[ChapterOutline]:
        outlines: list[ChapterOutline] = []
        for chapter_number in range(1, config.chapters + 1):
            chapter_id = f"ch_{chapter_number:02d}"
            if chapter_number == 1:
                anchor = "承接序幕，主角带伤进入青石城。"
                goal = "找到安全落脚点并确认城内局势。"
                hook = "主角发现城门封锁异常。"
                summary = "李明入城后需要隐匿踪迹，同时判断敌人是否已经渗入城内。"
            else:
                anchor = "承接上一章结尾，主角已经意识到城中搜捕升级。"
                goal = "围绕密信线索逼近追杀源头。"
                hook = "密信内容或送信人身份出现新疑点。"
                summary = "李明在更高压力下继续调查，必须在暴露前确认谁在操控搜捕。"
            outlines.append(
                ChapterOutline(
                    chapter_id=chapter_id,
                    chapter_number=chapter_number,
                    title=f"第{chapter_number}章 夜入青石城" if chapter_number == 1 else f"第{chapter_number}章 封锁之下",
                    continuity_anchor=anchor,
                    goal=goal,
                    hook=hook,
                    summary=summary,
                )
            )
        return outlines

    def create_scene_beats(
        self,
        config: BookConfig,
        chapter_outline: ChapterOutline,
    ) -> list[Beat]:
        beats: list[Beat] = []
        for scene_number in range(1, config.scenes_per_chapter + 1):
            scene_id = f"{chapter_outline.chapter_id}_sc_{scene_number:02d}"
            if chapter_outline.chapter_number == 1 and scene_number == 1:
                characters = ["李明"]
                conflict = "李明忍着伤势穿过西街，寻找暂时藏身处，同时观察城门附近是否有人追来。"
                result = "李明确认城门守卫比平时更多，判断搜捕已经提前开始。"
            elif chapter_outline.chapter_number == 1:
                characters = ["李明", "掌柜"]
                conflict = "李明在旧客栈试探掌柜口风，想低调住下，又怕对方已经被收买。"
                result = "李明得知城门提前封锁，且今晚有陌生人打听过带伤外来客。"
            elif scene_number == 1:
                characters = ["李明"]
                conflict = "李明拆看密信外层痕迹，试图确认送信人是否故意将他引入青石城。"
                result = "李明发现密信封口被二次处理，确认送信链条里另有第三方插手。"
            else:
                characters = ["李明", "掌柜"]
                conflict = "李明再次试探掌柜，逼问打听自己的人具体特征，同时权衡是否连夜转移。"
                result = "李明锁定一名与旧案有关的青衣访客，决定主动出门追查。"

            beats.append(
                Beat(
                    chapter_id=chapter_outline.chapter_id,
                    scene_id=scene_id,
                    continuity_anchor=chapter_outline.continuity_anchor,
                    characters=characters,
                    core_conflict=conflict,
                    scene_result=result,
                    pov="第三人称限制视角-李明",
                    target_words=1000,
                )
            )
        return beats

    def build_summary(self, scene_id: str, beat: Beat) -> dict[str, str]:
        return {
            "scene_id": scene_id,
            "summary": beat.scene_result,
            "arc_goal": beat.core_conflict,
        }
