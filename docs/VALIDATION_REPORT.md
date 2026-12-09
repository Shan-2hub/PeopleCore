# PeopleCore validation and deployment report

Updated: 10 December 2026. This report distinguishes automated checks, local user evidence and cloud deployment status.

## Automated checks

| Check | Result | Evidence |
|---|---|---|
| API TypeScript typecheck | Passed | GitHub Actions Node job on commit 61692f9 |
| API Jest/Supertest | Passed | GitHub Actions Node job |
| Frontend TypeScript typecheck | Passed | GitHub Actions Node job |
| Payroll pytest | Passed | GitHub Actions Python payroll job |
| Analytics pytest | Passed | GitHub Actions Python analytics job |
| Docker builds | Passed | GitHub Actions builds API, Payroll, Analytics and Web |
| Full CI quality gates | Passed | https://github.com/Shan-2hub/PeopleCore/actions/runs/48422749148 |
| Local Docker Compose | Passed | User's Windows output showed all seven containers up |
| Local API health | HTTP 200, database connected | User-run GET localhost:4017/api/v1/health |

## Hosted deployment

| Service | URL | Status |
|---|---|---|
| Web | https://peoplecore-web-jogg.onrender.com | Render deployment live |
| Express API | https://peoplecore-api-jogg.onrender.com | Render deployment live |
| Payroll | https://peoplecore-payroll-jogg.onrender.com | Render deployment live |
| Analytics | https://peoplecore-analytics-jogg.onrender.com | Render deployment live |

The API startup script creates the separate `peoplecore` PostgreSQL schema, appends `schema=peoplecore` to the Prisma connection URL, then runs `prisma db push`. The Render runtime log recorded successful Prisma schema synchronization and `PeopleCore API listening on 4000`. A read-only database catalog check confirmed 23 tables under `peoplecore`.

## Shared Postgres/Redis isolation

The pre-existing FinCore Postgres instance was reused without altering other schemas. PeopleCore's initialization command is limited to `CREATE SCHEMA IF NOT EXISTS peoplecore`; Prisma is explicitly pointed to that schema. Existing Redis/Key Value is reused with BullMQ's `peoplecore` prefix. No other application resources were renamed, deleted or reconfigured.

## Functional and test limitations

- The hosted Render free deployment does not include a background worker. Queued SMTP/calendar outbox events are not processed in the hosted setup.
- The AI provider is deterministic mock mode. A real hosted LLM has not been configured or demonstrated.
- Retrieval uses feature-hash vectors rather than pgvector or a managed embedding service.
- Render document upload path is `/tmp/peoplecore-uploads`, which is ephemeral. Configure persistent object storage before relying on uploaded documents.
- Payroll export is mock CSV only; no bank transfer or real payment is made.
- A Playwright end-to-end recording, encrypted offsite backup/restore evidence and external monitoring are not yet available.

## Shared free database expiry

The reused Render Postgres free instance reports an expiry date of **3 January 2027**. It is a temporary demo datastore and has no production backup guarantee. Keep synthetic demo records only and back up any required work before that date.

## Leave form

Leave requests require the authenticated user to be linked to an Employee record. First-time Admin signup does not automatically create an employee profile. Use an employee account for a self-service leave submission. The reason must be at least eight characters.

## Security and privacy

Use synthetic records only. Do not add real employee payroll information, credentials or other sensitive data. Keep `.env` out of GitHub. Render generated JWT/webhook secrets were set by the Blueprint and are not committed to the repository.
