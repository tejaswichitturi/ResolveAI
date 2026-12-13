
import re
from tools.compliance_tool import compliance_tool


class ComplianceAgent:

    def analyze_request(self, user_request):

        policy_result = compliance_tool.inspect_calling_policy()

        if not policy_result.get("ok"):
            return {
                "ok": False,
                "error": policy_result.get("error")
            }

        rules = policy_result.get("rules", [])

        if not rules:
            return {
                "ok": False,
                "error": "No calling policy found. Manual review is required."
            }

        mandatory_rules = [
            rule for rule in rules
            if rule["mandatory"] == 1
        ]

        if not mandatory_rules:
            return {
                "ok": False,
                "error": "No mandatory calling policy found. Manual review is required."
            }

        current_rule = mandatory_rules[0]
        current_limit = current_rule["allowed_until"]

        # Extract a requested time, such as 8 PM or 20:30.
        match = re.search(
            r"\b(\d{1,2})(?::(\d{2}))?\s*(am|pm)\b|\b([01]?\d|2[0-3]):([0-5]\d)\b",
            user_request.lower()
        )

        requested_limit = None

        if match:
            if match.group(1):
                hour = int(match.group(1))
                minute = int(match.group(2) or 0)
                meridiem = match.group(3)

                if hour < 1 or hour > 12:
                    return {
                        "ok": False,
                        "error": "Invalid requested time."
                    }

                if meridiem == "pm" and hour != 12:
                    hour += 12
                elif meridiem == "am" and hour == 12:
                    hour = 0

            else:
                hour = int(match.group(4))
                minute = int(match.group(5))

            requested_limit = f"{hour:02d}:{minute:02d}"

        if requested_limit is None:
            return {
                "ok": True,
                "status": "needs_clarification",
                "current_policy": current_limit,
                "message": (
                    "Please specify the requested calling time "
                    "so it can be checked against the policy."
                )
            }

        if requested_limit > current_limit:
            return {
                "ok": True,
                "status": "violation_detected",
                "current_policy": current_limit,
                "requested_policy": requested_limit,
                "mandatory": True,
                "policy_source": current_rule["source"],
                "recommendation": (
                    "The requested extension exceeds the mandatory "
                    "calling limit. Do not apply this change without "
                    "authorized compliance approval."
                ),
                "approval_required": True
            }

        return {
            "ok": True,
            "status": "compliant",
            "current_policy": current_limit,
            "requested_policy": requested_limit,
            "mandatory": True,
            "message": (
                "The requested calling limit does not exceed "
                "the existing mandatory policy."
            ),
            "approval_required": False
        }


compliance_agent = ComplianceAgent()
