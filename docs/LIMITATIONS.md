# Known Limitations and Unresolved Problems

1. This is a local demonstration sandbox, not a production-ready enterprise platform.
2. The sample collection records and 7 PM policy are seeded demonstration data.
3. Natural-language classification and PRD drafting can be wrong; confidence and human review are required.
4. Authentication is not fully implemented. The conflict approval role check is demonstration-only.
5. No real GitHub PR creation, production logs, production APIs, deployment or messaging integration exists.
6. The failed-resolution scenario simulates bounded test failure and escalation; it does not attempt arbitrary source-code edits.
7. The evaluation suite covers five workflow examples, not statistical model evaluation.
8. A production system needs tenant isolation, secrets management, permission-scoped connectors, rate limits, monitoring, backups and security review.
