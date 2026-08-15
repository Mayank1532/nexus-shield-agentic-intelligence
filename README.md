# NEXUS-SHIELD
## Self-Validating Live Intelligence Agent

> Project 9 — Advanced GenAI / Agentic AI Portfolio

## Status

**Phase 0 — Foundation — COMPLETE**

Implementation has not started.

## Project Objective

NEXUS-SHIELD is designed to combine private knowledge, live web/API information and MCP-based tool execution while validating evidence, detecting conflicts and assessing whether the available evidence is trustworthy enough to support a response.

## Core Problem

Current GenAI and RAG systems can confidently combine stale, incomplete, conflicting or unreliable information and still produce an answer.

NEXUS-SHIELD is designed to answer two questions:

1. What is the answer?
2. Is the available evidence trustworthy enough to answer?

## Target Architecture

User Query
→ Query Planning
→ Private RAG
→ Live Web/API Research
→ MCP Tool Orchestration
→ Evidence Collection
→ Source Verification
→ Conflict Detection
→ Confidence Assessment
→ Claude Reasoning
→ Grounded Response
→ Evaluation

## Planned Technology

- Python 3.12
- UV
- Claude
- MCP
- FastAPI
- Advanced RAG
- Live Web Data
- Live REST APIs
- Bruno
- Pytest
- DeepEval
- Promptfoo
- Ruff
- Mypy
- SonarQube
- Docker
- GitHub Actions
- AWS where justified

## Engineering Principles

- Validate before trusting.
- Measure before optimizing.
- Keep deterministic logic outside the LLM.
- Isolate expensive external/model operations.
- Treat external services as failure-prone.
- Keep scratch experiments outside production code.
- Maintain milestone Git checkpoints.
- Document limitations honestly.
- Avoid unnecessary multi-agent complexity.
- Do not add infrastructure without architectural justification.

## Repository Structure

See the repository tree for the current foundation.

## Development Phases

1. Foundation
2. Claude Gateway
3. Evidence Model
4. Advanced RAG
5. MCP
6. Live Intelligence
7. Agentic Planning
8. Evidence Validation
9. Conflict Detection
10. Confidence Assessment
11. Grounded Answering
12. Testing
13. DeepEval
14. Promptfoo
15. Security
16. Docker / CI/CD / SonarQube
17. AWS Deployment where justified
18. Final Release Gate

## Current Scope Rule

Do not declare the project production-ready until the completion gate defined in the Project 9 master specification has been verified.

## Documentation Deliverables

After project completion:

- Project Explanation / Learning Guide PDF
- Interview Q&A PDF
- Challenges / Problems / Drawbacks / Failure Analysis PDF

These final documents are intentionally not produced during development.

## License

To be decided before public release.

## Credential Strategy

Real external API credentials are intentionally deferred until the
**Final Validation & Verification Gate**.

Development and automated tests therefore do not require an Anthropic
API key.

At final validation, real credentials will be configured locally and
the following will be verified:

- Real API connectivity
- Authentication
- Model availability
- Response correctness
- Token usage
- Latency
- Timeout behavior
- External API failure handling
- End-to-end integration

**API keys must never be committed to Git.**
