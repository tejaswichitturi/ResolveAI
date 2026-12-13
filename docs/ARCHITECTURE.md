# Architecture and Design

## Design
A lightweight central orchestrator routes each request to a narrow capability. The LLM is used for natural-language classification and product clarification; deterministic Python tools perform sample database/policy inspection and record workflow state.

## Request lifecycle
1. Request and messages are persisted in SQLite.
2. The orchestrator selects a workflow.
3. The workflow gathers evidence or asks clarifying questions.
4. Results, classifications and actions are appended to the audit log.
5. Sensitive decisions require an authorised approval path or escalation.

## Trust boundaries
- Ollama is a language model, not a source of truth.
- SQLite sandbox records and policy JSON/rows are evidence only for the sandbox.
- No production connector or production write capability is configured.
- Proposed fixes are not deployed automatically.

## Trade-off
A single orchestrator and explicit tools were selected over a multi-agent framework to reduce latency, complexity and debugging risk for a short MVP.
