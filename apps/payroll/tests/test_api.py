from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_health(): assert client.get('/health').json()['status']=='ok'
def test_validation(): assert client.post('/calculate',json={'employeeId':'x','components':[],'standardHours':0,'overtimeMultiplier':1.5,'dailyRateDivisor':22,'currency':'INR'}).status_code==422
