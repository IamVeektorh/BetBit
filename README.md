# BetBit — Sportsbook Starter

This repository is a starter scaffold for an extensive sportsbook web application.

Components:

- Backend: FastAPI (Python)
  Quick start (requires Docker):

````powershell
# from repo root
docker-compose up --build
```markdown
# BetBit — Sportsbook Starter

This repository is a starter scaffold for an extensive sportsbook web application.

Components:

- Backend: FastAPI (Python)
- Frontend: React + Vite (TypeScript)
- Database: PostgreSQL (via Docker Compose)
- Containers: Docker + docker-compose

Quick start (requires Docker):

```powershell
# from repo root
docker-compose up --build
````

Services after compose:

- Backend: http://localhost:8000
- Frontend: http://localhost:3000

Local dev (without Docker)

Backend (Python):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
uvicorn backend.app.main:app --reload --port 8000
```

Frontend (npm):

```powershell
cd frontend
npm install
npm run dev
```

Important endpoints and features

- Health: `GET /api/health`
- Create user: `POST /api/users` (body: `email`, `password`, `full_name`)
- Obtain token: `POST /api/token` (OAuth2 form: `username` = email, `password`)
- WebSocket odds stream: `ws://localhost:8000/api/ws/odds` — receives JSON updates `{ type: "odds_update", market_id, odds }`

Notes

- The backend includes a simple JWT helper in `backend/app/auth.py` and an example `/api/token` route.
- The `odds_engine` simulates live odds and broadcasts via WebSocket (see `backend/app/odds_engine.py`).
- Database: `docker-compose` starts a Postgres service at `db:5432` for the backend. The `DATABASE_URL` env is set in `backend/.env` for containers.

Next steps you may want:

- Add tests (auth, websocket, odds endpoints)
- Implement migrations (Alembic) and run them on startup
- Add frontend login UI and protected routes

See `backend` and `frontend` folders for implementation details.
