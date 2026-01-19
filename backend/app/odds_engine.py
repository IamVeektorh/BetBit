import asyncio
import random
from .websocket import ConnectionManager

manager = ConnectionManager()

async def simulate_odds_updates():
    """Continuously generate simulated odds updates and broadcast to connected clients."""
    market_ids = [1, 2, 3]
    while True:
        update = {
            "type": "odds_update",
            "market_id": random.choice(market_ids),
            "odds": round(random.uniform(1.1, 6.0), 2)
        }
        await manager.broadcast(update)
        await asyncio.sleep(2)

# Helper to start the simulator from an event loop
def start_background_task(loop=None):
    import asyncio
    if loop is None:
        loop = asyncio.get_event_loop()
    loop.create_task(simulate_odds_updates())
