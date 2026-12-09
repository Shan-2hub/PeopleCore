# PeopleCore submission status

Updated: 10 December 2026

## Verification evidenced so far

| Area | Evidence | Status |
|---|---|---|
| Local Docker stack | User-run `docker compose up -d` showed PostgreSQL, Redis, API, Payroll and Analytics healthy; Web and Worker started. | Passed on the user's Windows machine |
| Express API health | User-run `GET http://localhost:4017/api/v1/health` returned HTTP 200 and `database: connected`. | Passed |
| API Docker build | User-run `docker compose build api` completed successfully after Prisma and TypeScript fixes. | Passed |
| Next.js production build | User's earlier Compose log showed `RUN npm run build` and image export completed. | Passed in the user's Docker build |
| Payroll service tests | `pytest -q`: 5 passed. | Passed in this build environment |
| Analytics service tests | `pytest -q`: 3 passed. | Passed in this build environment |
| API Jest/Supertest tests | Not run here. | Pending evidence |
| Full web/API typechecks and Playwright E2E | Not run here after the latest leave-form polish. | Pending re-verification |
| GitHub Actions | Workflow exists under `.github/workflows/ci.yml`; no run result captured yet. | Pending push/CI run |
| Cloud deployment, HTTPS, encrypted backup and restore drill | No deployment/evidence supplied. | Pending; local Compose is not a public deployment |

## Implementation boundaries to disclose

- AI defaults to the deterministic mock provider. The provider boundary supports an optional OpenAI-compatible service when configured; a live hosted model has not been configured or demonstrated.
- Retrieval uses deterministic feature-hash vectors rather than pgvector or a managed embeddings provider.
- Email and calendar delivery depend on SMTP/webhook credentials; without them, events remain in the local outbox.
- Payroll export is a mock CSV only. It does not make bank transfers or real payments.
- Documents use a private local Docker volume; cloud object storage and malware scanning are not configured.
- The local app is for synthetic data and educational evaluation, not a payroll/legal compliance certification.

## Leave workflow note

Leave submission is self-service and requires the signed-in user to be linked to an Employee row. The first organization Admin account created by sign-up is not automatically linked to an employee profile. For the reviewer demo, create an employee with an account password, sign in using that employee account, and submit leave. Manager/HR/Admin users then perform the approval stages. Leave reasons must contain at least eight characters.

## Remaining submission evidence

1. Rebuild the web image after the leave-form validation polish and re-test leave using a linked employee login.
2. Run API tests, Python tests, frontend typecheck, and the Playwright smoke test; retain terminal/CI output.
3. Push to the dedicated GitHub repository and retain the commit URL and GitHub Actions run.
4. Capture screenshots or a short demo showing sign-up, employee account, leave request/approval, payroll run/idempotency response, API docs, AI mock/fallback and audit trail.
5. Add a public HTTPS application/API URL only if you actually deploy and validate one.
