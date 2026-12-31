# Source code

Planned layout for the [architecture](../docs/07-architecture.md). The modules are placeholders.

| Folder | Content | Owner |
|---|---|---|
| `backend/` | FastAPI application with auth, document parsing, requirements, job recovery, review, export, admin and Alembic migrations | Sultan (S2), Kaisar (review API). P-06 proposes moving export ownership to Kaisar. |
| `frontend/` | Next.js application: upload, generation, review, traceability, export screens | Kaisar (S3) |
| `ai/` | Worker: AI pipeline, `LLMProvider` adapters (Ollama, vLLM, fake), prompts (versioned), verifier | Nuraly (S1) |

Every module is developed test-first where practical; see docs/09 for the gates.
