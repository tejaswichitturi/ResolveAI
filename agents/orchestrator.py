

from agents.product_agent import product_agent
from agents.compliance_agent import compliance_agent
from tools.database_tool import database_tool


class Orchestrator:

    SCENARIOS = {
        "bug_investigation": [
            "bug", "broken", "not working", "error",
            "issue", "incorrect", "mismatch", "discrepancy",
            "slow", "crash", "failed", "dashboard"
        ],
        "product_request": [
            "need", "want", "feature", "option",
            "download", "build", "add", "improve",
            "new functionality"
        ],
        "compliance_check": [
            "policy", "compliance", "permission",
            "unauthorized", "rule", "regulation",
            "access control", "calling hours",
            "calling time", "calls until",
            "call restriction", "call policy"
        ],
        "requirement_conflict": [
            "conflict", "disagree", "contradict",
            "different requirements", "stakeholder",
            "inconsistent"
        ],
        "failure_recovery": [
            "retry", "repeated failure", "failed again",
            "recovery", "rollback", "test failure",
            "previous fix failed"
        ]
    }

    def classify_request(self, user_message):

        message = user_message.lower()
        scores = {}

        for scenario, keywords in self.SCENARIOS.items():
            scores[scenario] = sum(
                1 for keyword in keywords
                if keyword in message
            )

        best_scenario = max(scores, key=scores.get)
        best_score = scores[best_scenario]

        if best_score == 0:
            return {
                "ok": False,
                "error": "Unable to classify request. More context is required."
            }

        return {
            "ok": True,
            "scenario": best_scenario,
            "reason": "Classified using matching request indicators.",
            "confidence": min(0.95, 0.60 + best_score * 0.10)
        }

    def process_request(self, user_message):

        classification = self.classify_request(user_message)

        if not classification["ok"]:
            return classification

        scenario = classification["scenario"]

        if scenario == "bug_investigation":

            investigation = (
                database_tool.investigate_collection_discrepancy()
            )

            return {
                "ok": investigation.get("ok", False),
                "scenario": scenario,
                "classification": classification,
                "investigation": investigation
            }

        if scenario == "product_request":

            product_result = product_agent.analyze_request(
                user_request=user_message
            )

            return {
                "ok": product_result.get("ok", False),
                "scenario": scenario,
                "classification": classification,
                "product_analysis": product_result
            }

        if scenario == "compliance_check":

            compliance_result = compliance_agent.analyze_request(
                user_request=user_message
            )

            return {
                "ok": compliance_result.get("ok", False),
                "scenario": scenario,
                "classification": classification,
                "compliance_analysis": compliance_result
            }

        return {
            "ok": True,
            "scenario": scenario,
            "classification": classification,
            "message": (
                "Request classified successfully. "
                "The specialized workflow is not implemented yet."
            )
        }


orchestrator = Orchestrator()

