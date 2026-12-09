# Data model and integrity constraints

Organization is the tenant root. Users belong to an organization and have one role. Employees may be linked to an account and have department, manager, shift and compensation history. The reporting relationship is self-referential. Attendance is unique per employee/work date; leave has explicit workflow status; balances are unique by employee/type/year. Payroll is unique by organization and pay period and by idempotency key. Payslips are unique per run/employee. Important writes produce audit events.

Prisma models: Organization, User, RefreshToken, Department, Employee, Shift, Attendance, LeaveBalance, LeaveRequest, SalaryComponent, EmployeeSalary, PayrollRun, Payslip, PerformanceReview, Document, AuditLog, KnowledgeChunk, AgentRun, PromptVersion, IntegrationEvent, AiRequest.

Concurrency: leave overlap is checked before insert and entitlement is updated in a serializable transaction at final approval. Attendance uniqueness prevents multiple records on a local work date. Payroll period and idempotency unique keys prevent duplicate run creation under retries; payslip uniqueness prevents duplicate line creation. For distributed payroll execution, retain an explicit idempotency key and add an outbox / reconciliation step before any future payment adapter.
