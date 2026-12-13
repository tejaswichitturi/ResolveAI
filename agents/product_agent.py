
class ProductAgent:

    def analyze_request(self, user_request, conversation_history=None):

        history = conversation_history or []
        request = user_request.lower()

        previous_user_messages = " ".join(
            str(message.get("content", ""))
            for message in history
            if message.get("role") == "user"
        ).lower()

        context = previous_user_messages + " " + request

        if "download" not in context and "report" not in context:
            return {
                "ok": False,
                "error": "Unsupported product request."
            }

        formats = [
            item for item in ["PDF", "Excel", "CSV"]
            if item.lower() in context
        ]

        periods = [
            item for item in ["daily", "weekly", "monthly", "custom"]
            if item in context
        ]

        users = []

        if "manager" in context:
            users.append("Managers")

        if "admin" in context or "administrator" in context:
            users.append("Administrators")

        questions = []

        if not formats:
            questions.append(
                "Which formats should be supported: PDF, Excel, or CSV?"
            )

        if not periods:
            questions.append(
                "Should reports be daily, weekly, monthly, or custom-date?"
            )

        if not users:
            questions.append(
                "Which users should have permission to download reports?"
            )

        if questions:
            return {
                "ok": True,
                "status": "needs_clarification",
                "understood_problem": "Users need an option to download collection reports.",
                "questions": questions[:2],
                "assumptions": []
            }

        prd = {
            "problem_statement": "Users need the ability to download collection reports.",
            "target_users": users,
            "user_workflow": [
                "User opens the reports section.",
                "User selects a reporting period.",
                "User selects an available file format.",
                "User downloads the generated report."
            ],
            "functional_requirements": [
                f"Support report downloads in {item} format."
                for item in formats
            ] + [
                f"Support {item} collection reports."
                for item in periods
            ],
            "non_functional_requirements": [
                "Only authorized users should download reports.",
                "Downloaded reports should contain accurate data."
            ],
            "acceptance_criteria": [
                "Authorized users can download reports.",
                "Downloaded reports use the selected format.",
                "Report data matches the selected reporting period."
            ],
            "success_metrics": [
                "Successful report download rate."
            ],
            "dependencies": [
                "Existing collection data source.",
                "User authentication and authorization."
            ],
            "assumptions": [],
            "open_questions": [
                "Which specific fields should each report contain?",
                "Should users be able to select custom date ranges?"
            ]
        }

        return {
            "ok": True,
            "status": "ready",
            "prd": prd
        }


product_agent = ProductAgent()
