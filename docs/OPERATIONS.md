# Operations and deployment controls

## Local stack
`docker compose up --build -d`; services expose health endpoints. Postgres, Redis and private upload data use named volumes. Python containers run non-root. All services live on a private Compose bridge network. Provider credentials are environment variables, never image layers.

## Backups and restore
For local backup:
```bash
docker compose exec -T postgres pg_dump -U "$POSTGRES_USER" "$POSTGRES_DB" > peoplecore-backup.sql
```
Restore into a disposable local database first:
```bash
cat peoplecore-backup.sql | docker compose exec -T postgres psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"
```
For production, use encrypted backup storage, retention policy, database-consistent snapshots, separate key custody, periodic restore drills and documented RPO/RTO. A local volume or a free ephemeral datastore is not a backup.

## Observability
The API emits structured JSON errors with request IDs and health/readiness routes. Worker events are logged by job ID and state. Analytics exposes query endpoints and health. Track HTTP latency/error rate, DB connections, Redis queue depth, worker retries/dead letters, payroll run count, attendance correction events, AI latency/usage, retrieval no-hit rate and approval outcomes. Never log secrets, salary values or raw prompt text.

## Release policy
Pull requests must run deterministic tests, security checks and image builds. Payroll rule and database migration changes require peer review. Deployments should target staging first and require approval for production. Keep a rollback release and last approved prompt/agent versions. External hosted deployments need a TLS reverse proxy / managed HTTPS, secrets manager and private database access.

## Feature flags and graceful degradation
Set `AI_ENABLED=false` to disable assistant and AI proposal features while normal HRMS workflows remain available. Set `AI_PROVIDER=mock` for reproducible demos. Email and calendar providers are optional; without provider credentials events are retained and worker emits a local outbox record. The payroll CSV endpoint is an export artifact only; it never initiates transfers.
