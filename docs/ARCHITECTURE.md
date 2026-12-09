# Architecture

```mermaid
flowchart LR
  U[Browser / Next.js] -->|HTTPS / JWT| API[Express REST API]
  API --> DB[(PostgreSQL system of record)]
  API --> R[(Redis / BullMQ)]
  API --> PY[FastAPI payroll]
  API --> AN[FastAPI analytics]
  R --> W[Integration worker]
  W --> OUT[SMTP / calendar adapters or local outbox]
  API --> FS[Private document volume]
```

## Data ownership
The Express API owns identity, organizations, employee directory, department and manager hierarchy, shifts, attendance, leave, salary components, payroll runs, payslips, performance reviews, document metadata, audit history, integration event state, retrieval chunks, AI request metadata, prompt versions and agent checkpoints. PostgreSQL is authoritative.

Payroll FastAPI owns no domain records. It is a pure input/output calculation service that uses `Decimal` and explicit half-up cent rounding. Analytics FastAPI exposes read-only SQL aggregates and owns no HR records. The worker reads queued IntegrationEvent rows and updates their delivery state; all outbox events are idempotently identified.

## Identity and access
First registration creates an organization and its administrator. The API issues a short-lived signed access token and a rotating opaque refresh token stored hashed in Postgres and delivered in an httpOnly cookie. Every HR resource is filtered by `organizationId`; the UI does not make authorization decisions. Role checks are applied at the route boundary. Payroll fields and restricted documents are not exposed to employee-role users.

## Workflows
- Leave: validate date range and overlaps, persist state, then manager approval (optional stage) and HR final approval; balance update is in a serializable transaction.
- Attendance: timestamped records store IANA timezone and UTC instants. Check-in/out transitions reject duplicates. Corrections carry a reason and audit event.
- Payroll: configured employee salary components feed the Python calculator. A unique organization/period and idempotency key prevent duplicate payroll runs; unique run/employee payslips prevent duplicate line items. Approval precedes CSV export.
- AI: approved record chunks carry organization, source, role scope, embedding version, revocation and retention metadata. Retrieval is filtered server-side. Agent proposal states checkpoint and stop at WAITING_APPROVAL; the human decision is recorded separately.
