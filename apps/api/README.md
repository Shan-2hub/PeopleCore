# Express API

- Port: 4000 in Compose, 4017 on host.
- OpenAPI/Swagger: `/api/docs`.
- Prisma schema: `prisma/schema.prisma`.
- `npm run dev`, `npm run typecheck`, `npm test`.
- New environments: `npx prisma generate && npx prisma db push`.

Authentication: first signup owns a new organization. Admin/HR can provision employee accounts when creating employee records by supplying an `accountPassword` of 12+ characters; the password is hashed and never returned. For production use a one-time invitation/password-reset flow rather than sharing an initial password.
