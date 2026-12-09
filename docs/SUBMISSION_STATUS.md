# PeopleCore submission status

Updated: 10 December 2026

## Verification evidenced so far

| Area | Evidence | Status |
|---|---|---|
| Local Docker stack | User-run `docker compose up -d` showed PostgreSQL, Redis, API, Payroll and Analytics healthy; Web and Worker started. | Passed on the user's Windows machine |
| Express API health | User-run `GET http://localhost:4017/api/v1/health` returned HTTP 200 and `database: connected`. | Passed |
| API Docker build | User-run `docker compose build api` completed successfully after Prisma and TypeScript fixes. | Passed |
| Next.js production build | User's earlier Compose log showed `RUN npm run build` and image export completed. | Passed in the user's Docker build |
| Payroll service tests | `python -m pytest -q`: 5 passed locally; this command also fixes CI import-path behavior. | Passed locally; CI rerun pending |
| Analytics service tests | `python -m pytest -q`: 3 passed locally; this command also fixes CI import-path behavior. | Passed locally; CI rerun pending |
| API Jest/Supertest tests | CI did not reach Jest because TypeScript typecheck failed; the typecheck config is corrected and must be rerun. | Pending CI rerun |
| API typecheck | CI reported TS6059 because tests were included under a `rootDir` of `src`; base typecheck config now allows tests while production build retains `rootDir: src`. | Fix prepared; CI rerun pending |
| Next.js production build | User-reported frontend Docker build after the latest project ZIP completed successfully. | Passed on user machine |
| Playwright E2E | Not run. | Pending evidence |
| GitHub Actions | Commit `7b5c35b` is pushed. The first workflow exposed two CI-only issues: TypeScript rootDir included tests outside src, and the pytest console entrypoint did not resolve the service package. Both are corrected in the current working tree; a new push and green rerun are still required. | Fix prepared; rerun pending |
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

1. Push the CI configuration fixes and retain the new GitHub Actions run.
2. Confirm API Jest/typecheck, Python tests, frontend typecheck, and the Playwright smoke test; retain terminal/CI output.
3. Re-test leave using a linked employee login and retain a screenshot of the submitted request and refreshed request table.
4. Capture screenshots or a short demo showing sign-up, employee account, leave request/approval, payroll run/idempotency response, API docs, AI mock/fallback and audit trail.
5. Add a public HTTPS application/API URL only if you actually deploy and validate one.
