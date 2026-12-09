# PeopleCore - HRMS / Workforce Management

A full-stack HRMS project covering employee lifecycle management, attendance, leave, payroll preparation, payslips, performance reviews, workforce analytics, secure documents, audit logs, and an AI-assisted read-only HR information workflow.

## Live deployment (Render)

- **Web application:** https://peoplecore-web-jogg.onrender.com
- **Express API:** https://peoplecore-api-jogg.onrender.com
- **API health:** https://peoplecore-api-jogg.onrender.com/api/v1/health
- **API Swagger:** https://peoplecore-api-jogg.onrender.com/api/docs
- **Payroll FastAPI docs:** https://peoplecore-payroll-jogg.onrender.com/docs
- **Analytics FastAPI docs:** https://peoplecore-analytics-jogg.onrender.com/docs

All four Render web services report a successful live deployment. The API creates and uses the separate `peoplecore` PostgreSQL schema (23 tables). Existing FinCore and EduSphere schemas remain separate. The existing MediCore Redis service is referenced with the BullMQ key prefix `peoplecore`; existing Redis configuration and other project services were not changed.

**Hosted-service caveats:** The free Render background-worker service is not deployed, so queued email/calendar integration events are not processed. AI uses deterministic mock mode. Document uploads are stored under the free service's temporary `/tmp` path and are not persistent across instance replacement. The shared free Postgres expires on **3 January 2027** and does not provide production backup guarantees. This is a demo deployment using synthetic data only.

## Stack
- Next.js App Router, React, TypeScript, Tailwind CSS, TanStack Query
- Node.js, Express REST API, Prisma ORM
- PostgreSQL
- Python, FastAPI payroll engine and workforce analytics service
- Redis, BullMQ queue definitions
- JWT access tokens, rotating httpOnly refresh cookie, bcrypt, RBAC and organization scoping
- Docker, Docker Compose, GitHub Actions
- Jest, Supertest, pytest, Playwright setup, OpenAPI and Postman

## Local ports
| Service | Host port |
|---|---:|
| Web | 3017 |
| Express API | 4017 |
| Payroll FastAPI | 8017 |
| Analytics FastAPI | 8018 |
| PostgreSQL | 5447 |
| Redis | 6397 |

## Run locally
Requirements: Docker Desktop with Compose, Git.

```powershell
Copy-Item .env.example .env
# Replace every secret with a long random value.
docker compose up --build -d
```

Open http://localhost:3017 and choose **Create workspace**. The first account creates an organization and receives the organization-owner Admin role. No demo credentials are pre-created.

Health/docs:
- Web: http://localhost:3017
- API health: http://localhost:4017/api/v1/health
- API Swagger: http://localhost:4017/api/docs
- Payroll docs: http://localhost:8017/docs
- Analytics docs: http://localhost:8018/docs

Stop without deleting data: `docker compose down`. The destructive local reset is `docker compose down -v`.

## Main workflows
1. Create an organization account (Admin) and sign in.
2. Add departments and employees; optionally provision employee login credentials.
3. Configure salary components and shifts.
4. Sign in with a linked employee account to clock in/out and submit leave. The initial Admin signup is not automatically an employee profile. Managers/HR approve leave; balance updates are transactional. Leave reasons must be at least eight characters.
5. Prepare a payroll period. The Python Decimal engine calculates payroll; unique period and payslip constraints prevent duplicate runs.
6. Employees see their own payslips; authorized HR/Payroll/Admin roles can access permitted payroll data.
7. Upload/download employee documents through authorized routes.
8. Add performance reviews and inspect audit events.
9. Ask the PeopleCore assistant questions grounded in authorized records. AI is read-only and cannot execute consequential actions.

## Architecture and data ownership
- **Next.js:** presentation, forms and typed API client. Backend authorization remains authoritative.
- **Express API:** owns identity, organizations, employees, attendance, leave, salary components, payroll records, reviews, document metadata, audit logs, prompt versions and agent checkpoints.
- **Payroll FastAPI:** stateless Decimal calculation service; it owns no HR data.
- **Analytics FastAPI:** read-only aggregates from PostgreSQL; it owns no HR records.
- **Redis/BullMQ:** queue configuration uses the `peoplecore` namespace prefix. A hosted worker is not included in the free Render deployment.
- **PostgreSQL:** system of record. Render deployment uses an isolated `peoplecore` schema in the existing shared database.

## AI, integrations and storage limitations
The default `mock` model is deterministic. The provider interface can be configured for an OpenAI-compatible endpoint, but no live provider is claimed. Retrieval uses deterministic feature-hash vectors rather than pgvector/managed embeddings. Email/calendar adapters require SMTP/webhook credentials and a running worker; queued events are not delivered in the current free deployment. Payroll export is a mock CSV only and never makes bank transfers. Hosted file uploads use ephemeral storage; use persistent object storage before relying on uploaded documents.

## Tests and CI
The latest GitHub Actions run passed all four jobs: Node typecheck/Jest, Payroll pytest, Analytics pytest and Docker image builds.

- Successful workflow: https://github.com/Shan-2hub/PeopleCore/actions/runs/48422749148
- Deployment/API schema commit: https://github.com/Shan-2hub/PeopleCore/commit/61692f9a7005e03e6536ef3a46a25ea33df0a6db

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
