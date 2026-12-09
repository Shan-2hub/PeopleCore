# PeopleCore database ER diagram

This diagram summarizes the main entities and foreign-key relationships represented in `apps/api/prisma/schema.prisma`. Fields are intentionally abbreviated; the Prisma schema is authoritative.

```mermaid
erDiagram
  Organization ||--o{ User : owns
  Organization ||--o{ Department : has
  Organization ||--o{ Employee : employs
  Organization ||--o{ Shift : defines
  Organization ||--o{ Attendance : records
  Organization ||--o{ LeaveRequest : receives
  Organization ||--o{ LeaveBalance : configures
  Organization ||--o{ SalaryComponent : defines
  Organization ||--o{ PayrollRun : processes
  Organization ||--o{ Payslip : stores
  Organization ||--o{ PerformanceReview : tracks
  Organization ||--o{ Document : stores
  Organization ||--o{ AuditLog : records
  Organization ||--o{ KnowledgeChunk : indexes
  Organization ||--o{ AgentRun : checkpoints
  Organization ||--o{ PromptVersion : versions
  Organization ||--o{ IntegrationEvent : queues
  Organization ||--o{ Holiday : defines
  Organization ||--o| PayrollConfiguration : configures

  User ||--o{ RefreshToken : rotates
  User o|--o| Employee : linked_profile
  Department o|--o{ Employee : groups
  Employee o|--o{ Employee : manages
  Shift o|--o{ Employee : assigned_to
  Shift o|--o{ Attendance : scheduled_for
  Employee ||--o{ Attendance : records
  Employee ||--o{ LeaveRequest : submits
  Employee ||--o{ LeaveBalance : owns
  Employee ||--o{ EmployeeSalary : earns
  SalaryComponent ||--o{ EmployeeSalary : assigns
  Employee ||--o{ Payslip : receives
  PayrollRun ||--o{ Payslip : generates
  Employee ||--o{ PerformanceReview : reviewed
  Employee o|--o{ Document : associated_with

  Organization {
    uuid id PK
    string name
  }
  User {
    uuid id PK
    uuid organizationId FK
    string email UK
    string role
  }
  Employee {
    uuid id PK
    uuid organizationId FK
    uuid userId FK_UK
    string employeeCode
    uuid managerId FK
    uuid departmentId FK
    uuid shiftId FK
  }
  Attendance {
    uuid id PK
    uuid employeeId FK
    date workDate
    datetime checkIn
    datetime checkOut
  }
  LeaveRequest {
    uuid id PK
    uuid employeeId FK
    date startDate
    date endDate
    decimal days
    string status
  }
  PayrollRun {
    uuid id PK
    uuid organizationId FK
    date periodStart
    date periodEnd
    string idempotencyKey
  }
  Payslip {
    uuid id PK
    uuid payrollRunId FK
    uuid employeeId FK
    decimal gross
    decimal deductions
    decimal net
  }
```

## Integrity notes

- A user can be linked to at most one employee profile (`Employee.userId` is unique); an employee profile may exist without a login.
- Employee code is unique per organization. Attendance is unique per employee/work date.
- Leave balance is unique per employee, leave type, and year.
- Payroll runs are unique per organization/pay period and per organization/idempotency key; payslips are unique per run/employee.
- All organization-owned records are tenant-scoped in the API. Review the Prisma schema for the complete attributes, indexes, and constraints.
