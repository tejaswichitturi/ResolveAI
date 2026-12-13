
from tools.conflict_tool import conflict_tool


class ConflictAgent:

    def analyze_requirements(
        self,
        request_id,
        topic,
        statement_a,
        statement_b
    ):

        if not all([
            request_id,
            topic,
            statement_a,
            statement_b
        ]):
            return {
                "ok": False,
                "error": "Both stakeholder requirements and a topic are required."
            }

        first = statement_a.strip().lower()
        second = statement_b.strip().lower()

        if first == second:
            return {
                "ok": True,
                "status": "no_conflict",
                "message": "Both stakeholders provided the same requirement."
            }

        # Detect an explicit disagreement for the current MVP.
        conflict_detected = (
            ("only" in first and "only" not in second)
            or ("only" in second and "only" not in first)
            or (
                any(word in first for word in ["must", "required", "mandatory"])
                and any(word in second for word in ["cannot", "must not", "prohibited"])
            )
            or (
                any(word in second for word in ["must", "required", "mandatory"])
                and any(word in first for word in ["cannot", "must not", "prohibited"])
            )
        )

        if not conflict_detected:
            return {
                "ok": True,
                "status": "needs_review",
                "message": (
                    "The requirements differ, but an actual contradiction "
                    "cannot be established automatically."
                ),
                "statement_a": statement_a,
                "statement_b": statement_b
            }

        result = conflict_tool.create_conflict(
            request_id=request_id,
            topic=topic,
            statement_a=statement_a,
            statement_b=statement_b
        )

        if not result.get("ok"):
            return result

        return {
            "ok": True,
            "status": "conflict_detected",
            "conflict_id": result["conflict_id"],
            "topic": topic,
            "stakeholder_requirements": {
                "A": statement_a,
                "B": statement_b
            },
            "recommendation": (
                "Both requirements are preserved. "
                "An authorized stakeholder must review and decide."
            ),
            "approval_required": True
        }


conflict_agent = ConflictAgent()
