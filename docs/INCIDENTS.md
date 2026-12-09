# Controlled incident simulations

Use synthetic accounts and amounts only. Capture request IDs, timestamps, log excerpts, database state, test added and restore result. No real payment or external bank instruction is permitted.

## Scenario A — duplicate payroll period
1. Create and calculate a period.
2. Repeat the same period with a new client idempotency key.
3. Confirm API returns 409 `PAYROLL_PERIOD_EXISTS`, no second run or second set of payslips.
4. Inspect `PayrollRun` unique period and `Payslip` unique run/employee constraints.
5. Add or run a regression test for repeated requests.

## Scenario B — unauthorized salary access
1. Create an employee account and a payroll run.
2. Sign in as employee; request organization payroll run or another employee payslip.
3. Confirm role-gated routes return 403 and employee payslip list only scopes to their linked Employee row.
4. Record request ID and regression test the role/tenant boundary.

## Scenario C — AI provider outage
1. Use the deterministic mock provider, then set `AI_ENABLED=false` and restart API.
2. Confirm `/ai/assistant` returns 503 safe response while leave, attendance and payroll APIs continue working.
3. Restore feature flag and verify the readiness path.

## Scenario D — integration provider failure
1. Configure an invalid calendar webhook in a non-production test environment.
2. Queue `CALENDAR_EVENT`; observe retries and FAILED event state.
3. Correct provider configuration and use a new event/idempotency key; verify completed status.

## Incident report template
- Detection and impact:
- Request / correlation IDs:
- Timeline:
- Root cause:
- Containment:
- Recovery and data consistency verification:
- Regression test:
- Prevention / owner:
