from fastapi import APIRouter, Depends, HTTPException, WebSocket
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from . import database, schemas, crud, auth
from .odds_engine import manager, start_background_task

router = APIRouter(prefix="/api")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/token")


async def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = auth.decode_token(token)
    if not payload or "sub" not in payload:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")
    email = payload["sub"]
    db = database.get_session()
    user = await crud.get_user_by_email(db, email)
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user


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


@router.get('/me')
async def read_me(current_user=Depends(get_current_user)):
    return {"email": current_user.email, "full_name": current_user.full_name, "balance": current_user.balance}


# Start background odds simulation when the module is imported by the running app
try:
    start_background_task()
except Exception:
    pass
