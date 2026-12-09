#!/bin/sh
set -eu

# Create/use only the isolated PeopleCore namespace in the shared Postgres database.
npx prisma db execute --url "$DATABASE_URL" --file ./prisma/peoplecore_schema.sql

case "$DATABASE_URL" in
  *\?*) export DATABASE_URL="${DATABASE_URL}&schema=peoplecore" ;;
  *)     export DATABASE_URL="${DATABASE_URL}?schema=peoplecore" ;;
esac

npx prisma db push
exec node dist/server.js
