from fastapi import FastAPI
from . import routes

app = FastAPI(title="BetBit API")
app.include_router(routes.router)


@app.on_event("startup")
async def startup_event():
    try:
        # start odds simulator background task
        from . import odds_engine
        odds_engine.start_background_task()
    except Exception:
        pass


@app.get("/")
async def root():
    return {"message": "BetBit API up"}
