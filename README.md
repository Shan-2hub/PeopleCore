# PeopleCore — HRMS / Workforce Management

A runnable monorepo implementing the PeopleCore project brief (15 mandatory assessments). It uses synthetic/tenant-owned data created through the UI and APIs; there is no seeded fake company or hardcoded user/password.

## Stack
- Next.js App Router + TypeScript + Tailwind + TanStack Query
- Node.js / Express REST API + Prisma ORM + PostgreSQL
- Python 3 / FastAPI payroll engine and workforce analytics service
- Redis + BullMQ worker
- JWT access tokens, rotating httpOnly refresh cookie, bcrypt, RBAC and organization scoping
- Docker Compose, GitHub Actions, Jest/Supertest, pytest, Playwright setup, OpenAPI and Postman collection

## Ports (chosen to avoid common existing local project ports)
| Service | Host port |
|---|---:|
| Web | 3017 |
| Express API | 4017 |
| Payroll FastAPI | 8017 |
| Analytics FastAPI | 8018 |
| PostgreSQL | 5447 |
| Redis | 6397 |

Change these in `.env` / `docker-compose.yml` if a port is already occupied. Container-to-container URLs use Compose service names and internal ports.

## Windows PowerShell port-check note

If your PowerShell policy blocks the unsigned helper script, run it in a one-off PowerShell process without changing your machine or user execution policy:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\check-ports.ps1
```

This bypass applies only to that child process. You can also skip the optional port-check script and run Docker Compose directly; Compose will report a host-port conflict if one exists.

## Run the whole stack
Requirements: Docker Desktop with Compose, Git.

```powershell
Copy-Item .env.example .env
# Edit .env and replace every secret with a long random value.
docker compose up --build -d
```
Open http://localhost:3017. Choose **Create workspace** to sign up. The first account creates its own organization and receives the organization-owner Admin role. No credentials are pre-created.

Check services:
- Web: http://localhost:3017
- API health: http://localhost:4017/api/v1/health
- API Swagger: http://localhost:4017/api/docs
- Payroll docs: http://localhost:8017/docs
- Analytics docs: http://localhost:8018/docs

Stop: `docker compose down`. Keep data: `docker compose down` (default named volumes persist). Reset local database: `docker compose down -v` (destructive).

## Local development without Docker
PostgreSQL and Redis must be running and `.env` must point at them. In each app directory run `npm install` / `pip install -r requirements.txt`. Apply schema:

```powershell
cd apps/api
npm install
npx prisma generate
npx prisma db push
npm run dev
```
In separate terminals:
```powershell
cd apps/payroll; python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -r requirements.txt; uvicorn app.main:app --host 0.0.0.0 --port 8017 --reload
cd apps/analytics; pip install -r requirements.txt; uvicorn app.main:app --host 0.0.0.0 --port 8018 --reload
cd apps/worker; npm install; npm run dev
cd apps/web; npm install; npm run dev -- --port 3017
```

## Required environment
See `.env.example`. Never commit `.env`. `JWT_ACCESS_SECRET`, `JWT_REFRESH_SECRET`, and `INTEGRATION_WEBHOOK_SECRET` must be changed before any shared deployment. Hosted model and email/calendar providers are optional; AI uses a deterministic local provider when `AI_PROVIDER=mock`. Core workflows do not depend on AI.

## Main workflows
1. Create an organization account (Admin) and sign in.
2. Add departments and employees; create employees with real names/contact info from your own synthetic test set.
3. Set salary components and shifts.
4. Sign in with a linked employee account to clock in/out and submit leave (the initial Admin sign-up is not automatically an employee profile). Managers/HR approve leave; balances are updated inside a serializable transaction.
5. Prepare a payroll period. Payroll is calculated by the Python Decimal engine; period uniqueness and payslip uniqueness prevent duplicate runs.
6. Employees can see their own payslips; HR / Payroll / Admin can see permitted workforce payroll records.
7. Upload and download employee documents through authorized API routes.
8. Add performance reviews. Audit events are recorded for important writes.
9. Ask the PeopleCore assistant questions grounded in authorized records. AI is assistive; it cannot execute consequential actions. The approval workflow records proposed actions and human approval.

## Architecture and boundaries
- **Next.js**: presentation, forms, typed fetch client; no business authorization is trusted here.
- **Express API**: source of truth for users, orgs, employees, attendance, leave, compensation, payroll records, reviews, documents, audit, prompt versions, agent checkpoints and integration events.
- **Payroll FastAPI**: stateless, deterministic Decimal calculation contract; it does not own HR data.
- **Analytics FastAPI**: read-only derived metrics from the shared Postgres datasource; not an owner of employee records.
- **Redis/BullMQ worker**: retry-safe outbox/event processing. The worker only handles idempotent `IntegrationEvent` records and can be restarted.
- **PostgreSQL**: system of record. Organization ID is included in business data and checked server-side.

## AI / retrieval / agent limitations (transparent)
The included `mock` model is deterministic and suitable for a no-paid-API demonstration. The provider interface is ready for an OpenAI-compatible endpoint via environment configuration, but no live provider is assumed or falsely claimed. The included retriever uses deterministic feature-hash vectors and role-filtered chunks; it is a documented local equivalent retrieval implementation, not pgvector. Only approved business record types are ingested. The assistant has read-only tools. Agent action proposals require an explicit authenticated human approval before any state change. AI can be disabled with `AI_ENABLED=false` without affecting HR workflows.

Email/calendar integration uses configured adapters and stores a delivery event/outbox record. No third-party credentials are embedded. Payroll/bank export is a **mock CSV export only** as required; it never sends real payment instructions. Document storage is local volume-backed, access-controlled and non-public.

## Tests and validation
The checks already executed for this package are recorded in `docs/VALIDATION_REPORT.md`. The Python payroll and analytics suites pass in the build environment. Docker builds, API/Next.js dependency-based checks, Playwright, and database/Redis integration tests still need to be run on the target machine; they were not claimed as passed.

```powershell
# API
cd apps/api; npm test
# Payroll
cd apps/payroll; pip install -r requirements.txt; pytest
# Analytics
cd apps/analytics; pytest
# Frontend typecheck
cd apps/web; npm install; npm run typecheck
```
`tests/e2e/peoplecore.spec.ts` contains a Playwright sign-up smoke test; install browser with `npx playwright install chromium` and start the stack before `npx playwright test`.

## Assessment map
| Assessment | Implementation in this repository |
|---|---|
| 01 HRMS frontend | Self-service/admin/manager screens and module navigation in `apps/web` |
| 02 HRMS APIs | Versioned Express REST routes in `apps/api/src/routes` |
| 03 HR database | Prisma schema, constraints, migration, organization-aware relationships |
| 04 HR data security | JWT refresh rotation, RBAC, org scoping, salary restrictions, document authorization, audit |
| 05 Python payroll | Decimal payroll calculator, explicit rounding, overtime, unpaid leave, test suite and benchmark |
| 06 FastAPI analytics | Headcount, attendance, leave utilization, hiring/attrition reports |
| 07 Attendance/leave | Shifts, overnight-aware timestamps, overlap validation and transactional balance changes |
| 08 Integrations | Secure document storage, email/calendar outbox adapters, mock payroll CSV export |
| 09 Docker HRMS stack | Multi-service Compose stack, health checks, non-root Python containers, network and volumes |
| 10 Git/payroll governance | CODEOWNERS, PR template, migration review guidance and release notes template |
| 11 CI/CD | GitHub Actions lint/type/test, Python tests and Docker build checks; deploy is approval-gated guidance only |
| 12 HR/payroll tests | Edge tests for rounding, duplicates, overnight shifts, overlap, access control and corrections |
| 13 API documentation | Express OpenAPI docs, Postman collection, schemas and error conventions |
| 14 Secure deployment | TLS-ready reverse proxy guidance, secrets/env separation, backup/restore and retention runbook |
| 15 Incident simulation | Incident playbook and controlled test scenarios for duplicate payroll, provider outage, auth boundary and failed jobs |

## Evidence / known limitations
- The code is a runnable educational baseline, not a legal/payroll compliance certification. Use synthetic data only, exactly as the handbook states.
- Real email/calendar OAuth, cloud object storage, cloud backups, managed DNS/TLS, external model credentials and a production monitoring vendor require user-owned provider accounts and configuration; these are not faked or billed by this project.
- For a public deployment, configure HTTPS, secure cookies, CORS allowlist, private database networking, secret management, automated encrypted backups and restore drills before using anything other than synthetic data.
- Render Free Postgres has lifecycle/storage limitations; use local Compose for the complete assessment/demo and only deploy with a datastore plan that matches retention requirements. Do not attach the shared FinCore/MediCore resources to this app without the required approval and schema isolation.

## Documents
- `docs/ARCHITECTURE.md`
- `docs/SECURITY.md`
- `docs/OPERATIONS.md`
- `docs/ASSESSMENTS.md`
- `docs/INCIDENTS.md`
- `docs/DATA_MODEL.md`
- `docs/DEMO_SCRIPT.md`
- `docs/VALIDATION_REPORT.md`
- `docs/ER_DIAGRAM.md`
- `docs/SUBMISSION_STATUS.md`
- `docs/GITHUB_SUBMISSION.md`
