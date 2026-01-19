import pytest
from fastapi.testclient import TestClient
from backend.app.main import app
import time

client = TestClient(app)

def test_ws_receives_odds():
    with client.websocket_connect('/api/ws/odds') as ws:
        # send a ping to let server loop continue
        ws.send_text('hello')
        # try to receive an update (simulator sends every ~2s)
        data = ws.receive_text(timeout=5)
        assert 'odds_update' in data
