# PeopleCore validation report

This report separates checks executed in the build environment from checks that require Docker, PostgreSQL/Redis services, or dependency installation.

## Executed successfully

| Check | Result | Evidence source |
|---|---|---|
| Payroll FastAPI tests (`pytest -q`) | 5 passed | Re-run in this build environment on 10 Dec 2026 |
| Analytics FastAPI tests (`pytest -q`) | 3 passed | Re-run in this build environment on 10 Dec 2026 |
| Python compile check (`compileall`) | Passed | Re-run in this build environment |
| TypeScript/TSX syntax transpilation | 0 syntax diagnostics for the leave UI and API client polish | Re-run in this build environment; syntax-only check |
| `docker-compose.yml` and GitHub Actions YAML parse | Passed | Parsed in this build environment |
| Project JSON files parse | Passed | Parsed in this build environment |
| API Docker production build | Passed | User's Windows Docker output: `docker compose build api` completed and image exported |
| Next.js production image build | Passed before latest leave-form polish | User's earlier Compose output showed `RUN npm run build` and image export completed |
| Full Compose startup | Passed | User's Windows output showed all seven services started; PostgreSQL, Redis, API, Payroll and Analytics healthy |
| Express API readiness | HTTP 200; `database: connected` | User-run `GET http://localhost:4017/api/v1/health` |

## Latest leave-form polish

The leave screen now loads the employee list needed by the leave-entitlement form, enforces a required leave type and a minimum eight-character reason in the browser, keeps submitted values when the API returns a validation error, and resets form state only after a successful save. Leave-request, holiday, and leave-entitlement forms now use separate state keys. The API client displays Zod field-level validation details rather than only the generic `Please check the submitted fields` message. Both modified web files passed a TypeScript syntax transpilation check; rerun the complete web Docker build and test a leave request on the user's machine before treating this final polish as validated.

## Not yet evidenced

- Express API Jest/Supertest test suite and full dependency-aware frontend typecheck after the latest leave polish.
- Playwright browser E2E tests and full API-to-Postgres/Redis integration boundary tests.
- GitHub Actions run result (the workflow is committed in the source tree but has not yet run on a PeopleCore repository).
- Public cloud deployment, HTTPS, encrypted offsite backups, restore drill, external monitoring, and public application/API URLs.
- Captured screenshots or a demo recording showing the required review scenarios.

Run the remaining automated checks on the target Windows machine after applying the leave-form patch. `scripts/verify.ps1` checks the four local HTTP service endpoints. `scripts/check-ports.ps1` checks the selected host ports before startup.

### API image Prisma CLI pin (December 10, 2026)

The first Compose attempt showed `npx prisma generate` downloading an unpinned Prisma 8 release candidate because the API package declared `@prisma/client` but did not declare the matching Prisma CLI. The API package now pins both `@prisma/client` and `prisma` to `6.19.3`, and the Dockerfile invokes the package script so the local pinned CLI is used. The user subsequently confirmed that `docker compose build api` completed successfully.

## Important implementation boundaries

- Sign-up creates a real organization and a real Admin account in PostgreSQL; no demo credentials or seeded fake company are included.
- `.env.example` contains configuration placeholders for secrets only. Replace them with locally generated secrets in `.env` before starting. It does not seed placeholder employees or salary records.
- Payroll output is a calculation and CSV export only. It does not send bank instructions or initiate payments.
- AI defaults to a deterministic local mock provider. The OpenAI-compatible provider is optional and requires the user's own server-side configuration. The retrieval baseline uses deterministic feature-hash vectors rather than pgvector/managed embeddings. The agent workflow records a human approval checkpoint and does not autonomously execute payroll or HR changes.
- Email and calendar integrations require SMTP/webhook configuration; without it, the event is retained as an auditable local outbox operation.
- Cloud hosting, managed HTTPS, encrypted offsite backups, external monitoring, and production restore drills require target-environment configuration and evidence. Local Docker Compose is the runnable assessment/demo environment.

### API image Prisma CLI pin (December 10, 2026)

The first Compose attempt showed `npx prisma generate` downloading an unpinned Prisma 8 release candidate because the API package declared `@prisma/client` but did not declare the matching Prisma CLI. The API package now pins both `@prisma/client` and `prisma` to `6.19.3`, and the Dockerfile invokes the package script so the local pinned CLI is used. This is a targeted build fix; rebuild the API image and verify the full Compose stack on the target Windows/Docker host.

