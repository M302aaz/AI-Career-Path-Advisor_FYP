# AI Career Path Advisor - FYP

Academic demo project: AI Career Path Advisor for Pakistani students.

- **Frontend:** React + TypeScript + Vite (`front-end/`)
- **Backend:** FastAPI + scikit-learn (`back-end/`)
- **Storage:** Local JSON files
- **Version:** 1.0.0

## Local Setup

### Backend

```bash
cd back-end
python -m venv venv

# Windows (PowerShell)
venv\Scripts\Activate.ps1

pip install -r requirements.txt
python ml/train_model.py
uvicorn main:app --reload
```

### Frontend

```bash
cd front-end
npm install
npm run dev
```

Set `VITE_API_URL=http://localhost:8000` in `front-end/.env` if needed.

## Railway Deployment

Deploy as **two services** from this repo:

| Service  | Root Directory | Start Command |
|----------|----------------|---------------|
| Backend  | `back-end`     | `uvicorn main:app --host 0.0.0.0 --port $PORT` |
| Frontend | `front-end`    | `npx serve -s dist -l $PORT` |

**Frontend env var:** `VITE_API_URL` = your backend Railway URL (set before build).

Both folders include `railway.toml` with build/start defaults.
