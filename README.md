# ResolveAI — Autonomous Product & Engineering Agent (MVP)

ResolveAI is a local-first demonstration platform that takes an ambiguous business request through clarification, classification, evidence gathering, product documentation, approval and escalation.

## Quick start (Windows PowerShell)

1. Install Python 3.10+ and optionally Ollama.
2. Start Ollama and ensure `qwen3:4b` is available:
   ```powershell
   ollama pull qwen3:4b
   ollama serve
   ```
   If Ollama is already running as a Windows service, do not start a second server.
3. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
4. Run:
   ```powershell
   python app.py
   ```
5. Open http://127.0.0.1:5000

The app uses a deterministic fallback for scenario routing if Ollama is unavailable. AI-generated product clarification uses Ollama when reachable.

## Five demonstration scenarios

Use the left-side scenario buttons in the UI:
1. Ambiguous collection dashboard bug: compares the seeded source-of-truth records with a deliberately flawed dashboard aggregation.
2. Agent productivity: asks for workflow and measurement context; creates a provisional PRD/questions.
3. Calls after 7 PM: reads a mandatory sample compliance rule and classifies the restriction as configuration/policy.
4. Conflicting export formats: stores both stakeholder statements and requires an admin/product-owner decision.
5. Failed autonomous resolution: shows failed validation attempts, bounded retry and escalation.

## Architecture

Browser UI → Flask API → workflow orchestrator → (Ollama for language tasks; local tools for evidence) → SQLite persistence and audit log.

The local sandbox is deliberately isolated. The application does not connect to production systems and does not perform production changes. Evidence from the seeded sandbox is labelled as sandbox evidence.

## Tests and evaluation

Run:
```powershell
pytest -q
```
Open the Evaluation section in the UI for the five workflow-level acceptance checks. These are implementation checks, not proof of general LLM accuracy.

## Roles and safety

The conflict-decision endpoint enforces an `admin` or `product_owner` role supplied by the caller. This is a demonstration-level role gate, not production authentication. Production deployment must derive roles from authenticated identities, protect secrets, validate all tool permissions server-side and require human review for source changes or deployments.

## Known limitations

- Ollama availability and model output quality affect natural-language PRD generation.
- The scenario router and sandbox evidence tools are intentionally narrow and designed for the five assignment demonstrations.
- The demo conflict approval role is not backed by a full identity provider.
- GitHub pull-request creation, real log/APM integrations, production database connectors and deployment automation are not implemented.
- Scenario 5 demonstrates bounded failed validation and escalation; it does not modify source code automatically.
- Evaluation checks workflow wiring, not model correctness across a representative production dataset.

## Decision log

See `docs/DECISION_LOG.md`. Never represent sandbox findings as production findings.
