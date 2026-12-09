# PeopleCore final submission checklist

## Before pushing

- [x] Include leave form polish in `apps/web/src/app/page.tsx` (remote `main` blob matches the locally built source).
- [x] Rebuild the frontend with `docker compose up --build -d web`; the user reported the build and containers succeeded.
- [ ] Sign in with a linked employee account and submit a leave request with a reason of at least eight characters.
- [ ] Verify the leave request appears in the table and remains after a page refresh.
- [ ] Sign in with a Manager (when assigned) and then HR/Admin to verify the approval stages and leave balance update.
- [ ] Re-run the API Jest/typecheck and Python tests; retain the terminal output.
- [ ] Confirm `.env` is ignored and contains no tracked secrets.

## Push to GitHub

Create an empty `PeopleCore` repository, then follow `docs/GITHUB_SUBMISSION.md`. Do not force-push. After pushing, confirm GitHub Actions is green and save the repository URL and latest commit URL.

## Evidence to submit

- [ ] GitHub repository URL and commit history.
- [ ] GitHub Actions green run after the CI configuration fix.
- [ ] Application screenshots or a short screen recording covering registration, employee account creation, attendance, leave request/approval, payroll calculation/idempotency, payslip, documents, assistant fallback/evidence, and audit trail.
- [ ] API documentation URL/collection and architecture + ER diagrams.
- [ ] Test report and known-limitations statement from `docs/SUBMISSION_STATUS.md`.
- [ ] Public HTTPS application/API URL only if an actual cloud deployment has been completed and verified.

## Accuracy note

Local Docker operation is verified, but local `localhost` URLs are not public deployments. The mock AI provider, deterministic feature-hash retrieval, local document volume, outbox-only external delivery when provider credentials are absent, and mock CSV payroll export must be disclosed to the evaluator. Do not claim live LLM, cloud object storage, SMTP/calendar delivery, bank transfer, public HTTPS deployment, backup/restore, or production monitoring unless separately configured and demonstrated.
