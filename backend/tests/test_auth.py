from fastapi.testclient import TestClient
from backend.app.main import app


def test_user_flow():
    with TestClient(app) as client:
        # create user
        u = {"email": "test@example.com", "password": "secret", "full_name": "Tester"}
        r = client.post('/api/users', json=u)
        assert r.status_code == 200
        # obtain token
        data = {'username': 'test@example.com', 'password': 'secret'}
        r2 = client.post('/api/token', data=data)
        assert r2.status_code == 200
        token = r2.json().get('access_token')
        assert token
        # call protected endpoint
        r3 = client.get('/api/me', headers={'Authorization': f'Bearer {token}'})
        assert r3.status_code == 200
        assert r3.json().get('email') == 'test@example.com'
