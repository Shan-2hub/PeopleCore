import os
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
from datetime import date
from fastapi import FastAPI, HTTPException, Header, Depends
import jwt

app = FastAPI(title='PeopleCore Workforce Analytics', version='1.0.0')
JWT_SECRET = os.getenv('JWT_ACCESS_SECRET', '')
RAW_DB = os.getenv('DATABASE_URL', '')
if RAW_DB:
    parts = urlsplit(RAW_DB)
    # Shared Render Postgres: keep analytics queries inside the isolated PeopleCore schema.
    query = [(k, v) for k, v in parse_qsl(parts.query) if k not in {'schema', 'options'}]
    query.append(('options', '-csearch_path=peoplecore'))
    DB = urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(query), parts.fragment))
else:
    DB = ''


def current_org(authorization: str | None = Header(default=None)):
    if not authorization or not authorization.lower().startswith('bearer '):
        raise HTTPException(401, 'Authentication required')
    try:
        claims = jwt.decode(authorization.split(' ', 1)[1], JWT_SECRET, algorithms=['HS256'])
        organization_id = claims.get('organizationId')
        role = claims.get('role')
        if not organization_id:
            raise ValueError('Missing organization')
        if role not in {'ADMIN', 'HR_OFFICER', 'MANAGER'}:
            raise HTTPException(403, 'Analytics access is restricted to managers and HR roles')
        return organization_id
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(401, 'Invalid access token') from exc


def query(sql, params=()):
    if not DB:
        raise HTTPException(503, 'Analytics datasource is not configured')
    try:
        import psycopg
        from psycopg.rows import dict_row
        with psycopg.connect(DB, row_factory=dict_row, connect_timeout=5) as con:
            with con.cursor() as cur:
                cur.execute(sql, params)
                return cur.fetchall()
    except ImportError as exc:
        raise HTTPException(503, 'PostgreSQL driver is not installed') from exc
    except Exception as exc:
        raise HTTPException(503, 'Analytics datasource unavailable') from exc


@app.get('/health')
def health():
    return {'status': 'ok', 'service': 'analytics'}


@app.get('/ready')
def ready():
    if not DB:
        return {'ready': False, 'reason': 'datasource_not_configured'}
    query('SELECT 1')
    return {'ready': True}


@app.get('/analytics/headcount')
def headcount(organization_id: str = Depends(current_org)):
    return query('SELECT status, "employmentType" AS employment_type, count(*)::int AS count FROM "Employee" WHERE "organizationId"=%s GROUP BY status, "employmentType" ORDER BY status, "employmentType"', (organization_id,))


@app.get('/analytics/attendance')
def attendance(start: date, end: date, organization_id: str = Depends(current_org)):
    if end < start:
        raise HTTPException(422, 'end must not precede start')
    return query('SELECT status, count(*)::int AS count FROM "Attendance" WHERE "organizationId"=%s AND "workDate" BETWEEN %s AND %s GROUP BY status ORDER BY status', (organization_id, start, end))


@app.get('/analytics/leave-utilization')
def leave_utilization(year: int, organization_id: str = Depends(current_org)):
    return query('SELECT "leaveType", sum(entitled)::numeric AS entitled, sum(used)::numeric AS used FROM "LeaveBalance" WHERE "organizationId"=%s AND year=%s GROUP BY "leaveType" ORDER BY "leaveType"', (organization_id, year))


@app.get('/analytics/hiring-attrition')
def hiring_attrition(year: int, organization_id: str = Depends(current_org)):
    sql = '''WITH hires AS (
      SELECT date_trunc('month', "hireDate")::date AS month, count(*)::int AS hires
      FROM "Employee" WHERE "organizationId"=%s AND extract(year from "hireDate")=%s GROUP BY 1
    ), exits AS (
      SELECT date_trunc('month', "terminationDate")::date AS month, count(*)::int AS attritions
      FROM "Employee" WHERE "organizationId"=%s AND "terminationDate" IS NOT NULL AND extract(year from "terminationDate")=%s GROUP BY 1
    )
    SELECT coalesce(hires.month, exits.month) AS month, coalesce(hires.hires,0)::int AS hires,
           coalesce(exits.attritions,0)::int AS attritions
    FROM hires FULL OUTER JOIN exits USING(month) ORDER BY month'''
    return query(sql, (organization_id, year, organization_id, year))
