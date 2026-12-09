import jwt
from fastapi.testclient import TestClient
from app import main
client=TestClient(main.app)
def test_health(): assert client.get('/health').json()['service']=='analytics'
def test_unauthorized_query_is_rejected(): assert client.get('/analytics/headcount').status_code==401
def test_invalid_date_range():
    main.JWT_SECRET='peoplecore-analytics-test-secret-at-least-32-chars'
    token=jwt.encode({'organizationId':'org-test','role':'MANAGER'},main.JWT_SECRET,algorithm='HS256')
    response=client.get('/analytics/attendance',headers={'Authorization':f'Bearer {token}'},params={'start':'2026-05-02','end':'2026-05-01'})
    assert response.status_code==422
