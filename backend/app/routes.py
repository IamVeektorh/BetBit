from fastapi import APIRouter, Depends, HTTPException, WebSocket
from fastapi.security import OAuth2PasswordRequestForm
from . import database, schemas, crud, auth
from .websocket import ConnectionManager
from .odds_engine import manager, start_background_task

router = APIRouter(prefix="/api")


@router.get('/health')
async def health():
    return {"status": "ok"}


@router.post('/users')
async def create_user(user: schemas.UserCreate):
    db = database.get_session()
    existing = await crud.get_user_by_email(db, user.email)
    if existing:
        raise HTTPException(status_code=400, detail='Email already registered')
    hashed = auth.get_password_hash(user.password)
    created = await crud.create_user(db, user, hashed)
    return created


@router.post('/token', response_model=schemas.Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    db = database.get_session()
    user = await crud.authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail='Incorrect username or password')
    access_token = auth.create_access_token({"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}


@router.websocket('/ws/odds')
async def odds_ws(websocket: WebSocket):
    # Use the odds_engine's manager so simulator and endpoint share connections
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except Exception:
        manager.disconnect(websocket)


# Start background odds simulation when the module is imported by the running app
try:
    start_background_task()
except Exception:
    pass
