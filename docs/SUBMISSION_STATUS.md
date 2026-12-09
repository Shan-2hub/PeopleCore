# PeopleCore submission status

Updated: 10 December 2026

## Current public deployment

| Service | Public URL | Render status |
|---|---|---|
| Next.js web | https://peoplecore-web-jogg.onrender.com | Live |
| Express API | https://peoplecore-api-jogg.onrender.com | Live |
| API health route | https://peoplecore-api-jogg.onrender.com/api/v1/health | Health-check path configured; service deployment is live |
| API Swagger | https://peoplecore-api-jogg.onrender.com/api/docs | Hosted route |
| Payroll FastAPI | https://peoplecore-payroll-jogg.onrender.com | Live |
| Analytics FastAPI | https://peoplecore-analytics-jogg.onrender.com | Live |

Render Blueprint: PeopleCore, Singapore region, free web-service plan. The latest API deployment uses commit `61692f9`.

## Shared-resource isolation

PeopleCore reuses the existing FinCore Postgres database only through a distinct `peoplecore` schema. The schema bootstrap creates `peoplecore` if absent; Prisma `db push` is run with `schema=peoplecore`. A read-only catalog query confirmed 23 tables in that schema. Existing schemas are separate and were not targeted by the migration.

PeopleCore references the existing MediCore Redis/Key Value service. BullMQ API queue definitions use the `peoplecore` prefix to namespace PeopleCore queue keys. No Redis configuration was changed. The queue still needs a running worker to process jobs.

## Verified evidence

| Area | Evidence | Status |
|---|---|---|
| Local Docker stack | User's Windows Compose output: seven containers started; Postgres, Redis, API, Payroll and Analytics healthy | Passed |
| Local Express API | User-run health request returned HTTP 200 and database connected | Passed |
| API and frontend Docker builds | User's Windows logs showed API and Next.js production builds complete | Passed |
| Payroll Python tests | GitHub Actions: `python -m pytest -q` | Passed |
| Analytics Python tests | GitHub Actions: `python -m pytest -q` | Passed |
| API typecheck and Jest | Latest GitHub Actions Node job | Passed |
| Docker image builds | API, Payroll, Analytics and Web image builds in GitHub Actions | Passed |
| GitHub Actions | https://github.com/Shan-2hub/PeopleCore/actions/runs/48422749148 | Passed |
| Render Payroll and Analytics | Both deployments marked live | Passed |
| Render Web | Deployment marked live | Passed |
| Render API | Deployment marked live; startup log says API listening on 4000 | Passed |
| PeopleCore schema | Read-only catalog query found 23 PeopleCore tables | Passed |

## Important hosted limitations

- The Render background worker is not deployed on the free-only plan. Queue jobs for SMTP email/calendar delivery will not be processed until a worker is provisioned. Core synchronous HR workflows remain available.
- AI uses deterministic mock mode; it is not a live hosted LLM.
- Retrieval uses deterministic feature-hash vectors rather than pgvector/managed embeddings.
- Document uploads are configured to `/tmp/peoplecore-uploads` in the free service, which is ephemeral and not durable.
- Payroll export is CSV-only and does not initiate real payments.
- No encrypted offsite backup/restore drill or external monitoring evidence is available.
- The reused free Postgres instance is due to expire on **3 January 2027** and is not suitable for retaining production HR/payroll data. Back up any needed data before expiry. This app uses synthetic data only.

## Leave workflow note

Leave submission requires a signed-in user linked to an Employee row. The first Admin account is not automatically an employee. For a demonstration, create an employee with an account password, sign in with that employee account, and submit leave. Managers/HR/Admin approve subsequent stages. A leave reason must contain at least eight characters.

## Remaining submission evidence

1. Capture live-site screenshots for sign-up, linked employee login, leave application/approval, payroll calculation, Swagger and audit trail.
2. Keep the successful GitHub Actions run URL and commit link in the LMS submission.
3. Demonstrate the local worker/outbox flow or clearly disclose that the hosted free deployment does not run the worker.
4. Do not claim persistent hosted document storage, live email/calendar delivery, real payments, live LLM, offsite backups or production monitoring.
