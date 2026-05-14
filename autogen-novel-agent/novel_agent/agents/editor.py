from __future__ import annotations

from novel_agent.schemas import Beat, ReviewIssue, ReviewResult, SceneDraft


class EditorAgent:
    banned_phrases = [
        "总而言之",
        "不禁感叹",
        "仿佛时间都静止了",
        "命运的齿轮",
    ]

    def review(self, beat: Beat, draft: SceneDraft) -> ReviewResult:
        issues: list[ReviewIssue] = []

        for banned in self.banned_phrases:
            if banned in draft.text:
                issues.append(
                    ReviewIssue(
                        type="style_issue",
                        severity="medium",
                        message=f"出现高频 AI 表达“{banned}”。",
                        suggestion="替换为更符合人物视角的自然表达。",
                    )
                )

        if beat.scene_result not in draft.text:
            issues.append(
                ReviewIssue(
                    type="outline_violation",
                    severity="high",
                    message="正文没有明确写出场景结果。",
                    suggestion="补全 Beat 要求的场景结果，不要只写过程。",
                )
            )

        for forbidden in ["黑衣刺客", "神秘老人", "远古法宝"]:
            if forbidden in draft.text:
                issues.append(
                    ReviewIssue(
                        type="outline_violation",
                        severity="high",
                        message=f"正文新增了未在 Beat 中出现的元素：{forbidden}。",
                        suggestion="删除未授权新实体，回到既定冲突边界。",
                    )
                )

        if "第三人称限制视角" not in beat.pov:
            issues.append(
                ReviewIssue(
                    type="pov_issue",
                    severity="high",
                    message="Beat 未锁定 POV。",
                    suggestion="明确当前场景 POV。",
                )
            )

        decision = "PASS" if not issues else "REJECT"
        return ReviewResult(scene_id=beat.scene_id, decision=decision, issues=issues)
