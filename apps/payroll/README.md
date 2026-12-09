# Payroll calculation service

Stateless calculation contract. Uses Python `Decimal`, ROUND_HALF_UP cents, configured component types, overtime and unpaid leave. It never performs payments. Run `uvicorn app.main:app --port 8017`; docs at `/docs`; `pytest` for tests.
