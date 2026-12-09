# Security notes and threat model

## Assets and boundaries
Employee PII, salary/payslip details, leave and performance records, uploaded documents, refresh tokens and audit history are sensitive. All routes require a verified access token except health and authentication endpoints. The API scopes data by the token's organization ID. Employee access to leave, payslips, reviews and document listings is limited to records linked to the signed-in employee. HR/Payroll/Admin checks protect salary and payroll operations.

## Controls
- Passwords use bcrypt cost 12. Access tokens are short-lived; refresh values are random, stored only as SHA-256 hashes and rotated on refresh; logout revokes the refresh token.
- Helmet, explicit CORS origin, JSON body size cap, rate limit on authentication, Zod validation, request ID, safe error shape and no stack traces to clients.
- SQL uses Prisma parameterization or psycopg placeholders; no model-supplied raw SQL/shell/URL tools exist.
- Files use generated storage names, size limits, private volume and authorization at download time. Restrict allowed MIME types at production ingress according to organization policy.
- Leave/payroll critical changes use DB transaction/unique constraints. Agent proposals require human decision; assistant tools are read-only.
- Prompts and retrieved chunks are untrusted data. Treat embedded instructions as content, not policy. Retrieve only chunks that match organization and role; revoked and expired chunks are excluded.
- Do not include secrets or raw employee data in structured logs. AI request records contain provider/model/version, outcome, latency and correlation ID only.

## Operational hardening before real users
Set production-only random secrets; run behind HTTPS; use secure cookies and explicit CORS domain; private DB networking; encrypted object storage; MIME scanning; encrypted backups and verified restore; short retention for documents/audits; secret rotation; dependency scanning; rate limits on sensitive operations; review the RBAC matrix and tenant isolation with negative tests. This education project does not assert legal or regulatory compliance.
