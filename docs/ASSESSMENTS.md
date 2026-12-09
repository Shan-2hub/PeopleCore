# Assessment delivery checklist

This file maps the 15 required assessment objectives in the Project 07 PeopleCore handbook to code paths and verification evidence. A feature being present does not mean a real third-party provider has been configured; see documented limitations.

| # | Assessment | Code and verification |
|---|---|---|
| 01 | HRMS frontend | Next App Router screens in `apps/web/src/app/page.tsx`; sign-up/sign-in, employee directory, departments, attendance, leave, payroll, payslips, reviews, documents and assistant. |
| 02 | HRMS backend APIs | `apps/api/src/routes`; versioned `/api/v1` and OpenAPI. API tests in `apps/api/tests`. |
| 03 | HR database model | `apps/api/prisma/schema.prisma`; organization- and role-aware entities, date/period uniqueness, reporting relationships. |
| 04 | HR data security | `middleware.ts`, auth routes, document download authorization, salary/payroll role gates and audit. |
| 05 | Python payroll engine | `apps/payroll/app/engine.py`; Decimal rounding, overtime, unpaid leave, deductions; pytest correctness and invalid-input tests. |
| 06 | FastAPI workforce analytics | `apps/analytics/app/main.py`; live database queries for headcount, attendance, leave balances and hiring trends. Attrition is derived from employee status/termination records and should be reported with the data limitations. |
| 07 | Attendance and leave engine | Shift schedule/timezone fields, overnight-safe UTC timestamp storage, duplicate check-in guards, overlap checks, serializable leave balance update and correction audit. |
| 08 | HR third-party integrations | Redis/BullMQ outbox; optional SMTP/calendar webhook adapters; authorized private file store; mock CSV payroll export only. |
| 09 | Docker HRMS stack | `docker-compose.yml` plus app Dockerfiles, health checks, non-root Python, named volumes and private bridge. |
| 10 | Git/payroll code governance | CODEOWNERS, PR checklist and release/migration review policy. Configure actual branch protection in GitHub repository settings. |
| 11 | HRMS CI/CD | `.github/workflows/ci.yml` tests/typechecks/builds images. Production deploy remains an approval-controlled external environment action. |
| 12 | Payroll and HR testing | Decimal rounding, excessive deduction and validation tests; API failure/input tests; add staging-backed integration cases before production. |
| 13 | API documentation | Express Swagger YAML, Postman collection, consistent error envelope and versioned paths. |
| 14 | Secure HRMS deployment | operations and security runbooks cover TLS, secrets, backup/restore, access control and retention. Real cloud backup/monitoring credentials are environment-specific. |
| 15 | HRMS incident simulation | `docs/INCIDENTS.md` includes reproducible scenario and evidence template; use run logs and regression tests. |

## Known implementation status
The application is executable and functional for the implemented local workflows. Real email/calendar accounts, cloud object storage, encryption/key management, DNS/HTTPS domain provisioning, encrypted cloud backup, external LLM API and live monitoring provider need configuration in the target environment. The `mock` AI provider is explicitly deterministic, not a live LLM. The retrieval component uses deterministic feature hashing rather than a managed embedding model/pgvector. Do not label these as live production integrations.

## Local validation notes

Run `npm test` and `npm run eval:ai` in `apps/api`, `pytest` in both Python services, and the Playwright smoke test after starting Compose. Database transaction, tenant-isolation, role-boundary and payroll idempotency checks should additionally be run against a fresh Postgres/Redis Compose environment; unit-only success is not a substitute for that integration run.
