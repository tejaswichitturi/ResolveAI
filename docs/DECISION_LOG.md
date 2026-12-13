# Decision Log

| Decision | Considered | Implemented | Reason |
|---|---|---|---|
| Agent architecture | Multi-agent framework vs central orchestrator | Central orchestrator with specialised functions | Easier to inspect, test and explain; fewer uncontrolled agent handoffs |
| LLM | Cloud API vs local model | Ollama Qwen3 with deterministic fallback | Local execution, no API key requirement, predictable demo fallback |
| Persistence | In-memory vs database | SQLite | Conversation, decisions, approvals and audit survive process restart |
| Bug investigation | LLM-only reasoning vs executable tools | SQL evidence tool | Model must not invent database findings |
| Production changes | Automatic deployment vs human review | No production write access | Prevents unauthorised changes |
| Conflict resolution | Last-write-wins vs explicit approval | Preserve both statements and approval record | No silent requirement overwrite |
| Failed fixes | Infinite retries vs bounded retry | Two attempts then escalation | Avoids loops and unsafe repeated actions |
