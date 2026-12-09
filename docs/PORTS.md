# Local port allocation

Host ports allocated for this project: 3017 web, 4017 API, 8017 payroll, 8018 analytics, 5447 PostgreSQL, 6397 Redis. Compose internal ports are 3000, 4000, 8017, 8018, 5432 and 6379. If any allocated port conflicts with another running project, edit `.env` host ports; service-to-service URLs stay on internal ports.
