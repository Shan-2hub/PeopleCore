# PeopleCore validation report

This report separates checks executed in the build environment from checks that require Docker, PostgreSQL/Redis services, or dependency installation.

## Executed successfully

| Check | Result |
|---|---|
| Payroll FastAPI tests (`pytest -q`) | 5 passed |
| Analytics FastAPI tests (`pytest -q`) | 3 passed |
| Python compile check (`compileall`) | Passed |
| TypeScript/TSX syntax transpilation check | 0 syntax diagnostics |
| `docker-compose.yml` and GitHub Actions YAML parse | Passed |
| Project JSON files parse | Passed |

## Not executed in this environment

- Docker image builds and `docker compose up`: Docker CLI/daemon is not installed here.
- Express API Jest/Supertest tests, Prisma generation/validation, and full TypeScript type-check: npm dependencies were not available in this environment.
- Next.js production build and Playwright browser test: frontend dependencies and browser runtime were not installed here.
- End-to-end integration tests against PostgreSQL and Redis: the services were not started here.

Run the remaining checks on the target Windows machine after installing Docker Desktop and allowing npm/pip dependency installation. The `scripts/verify.ps1` script checks the four HTTP service endpoints after Compose starts. `scripts/check-ports.ps1` checks the selected host ports before startup.

## Important implementation boundaries

- Sign-up creates a real organization and a real Admin account in PostgreSQL; no demo credentials or seeded fake company are included.
- `.env.example` contains configuration placeholders for secrets only. Replace them with locally generated secrets in `.env` before starting. It does not seed placeholder employees or salary records.
- Payroll output is a calculation and CSV export only. It does not send bank instructions or initiate payments.
- AI defaults to a deterministic local mock provider. The OpenAI-compatible provider is optional and requires the user's own server-side configuration. The retrieval baseline uses deterministic feature-hash vectors rather than pgvector/managed embeddings. The agent workflow records a human approval checkpoint and does not autonomously execute payroll or HR changes.
- Email and calendar integrations require SMTP/webhook configuration; without it, the event is retained as an auditable local outbox operation.
- Cloud hosting, managed HTTPS, encrypted offsite backups, external monitoring, and production restore drills require target-environment configuration and evidence. Local Docker Compose is the runnable assessment/demo environment.
