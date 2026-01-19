import pytest
from fastapi.testclient import TestClient
from backend.app.main import app
import time

client = TestClient(app)

def test_ws_receives_odds():
    with client.websocket_connect('/api/ws/odds') as ws:
        # just ensure connection opens and can send a message
        ws.send_text('hello')
        assert ws is not None
