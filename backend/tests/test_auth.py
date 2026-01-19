import pytest
from httpx import AsyncClient
from backend.app.main import app

@pytest.mark.asyncio
async def test_user_flow(tmp_path):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # create user
        u = {"email": "test@example.com", "password": "secret", "full_name": "Tester"}
        r = await ac.post('/api/users', json=u)
        assert r.status_code == 200
        # obtain token
        data = {'username': 'test@example.com', 'password': 'secret'}
        r2 = await ac.post('/api/token', data=data)
        assert r2.status_code == 200
        token = r2.json().get('access_token')
        assert token
        # call protected endpoint
        r3 = await ac.get('/api/me', headers={'Authorization': f'Bearer {token}'})
        assert r3.status_code == 200
        assert r3.json().get('email') == 'test@example.com'
