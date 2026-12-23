# IPO INTELLIGENCE

> **Research. Analyse. Predict. Understand the Market.**

An institutional-grade Indian IPO Research, Valuation, GMP Intelligence, Live Data Automation & Listing Prediction Platform supporting all four IPO lifecycle stages.

## Modules Implemented (Phases 1–6)

1. **Foundation & Architecture**: Flask REST API factory, SQLAlchemy models, Pydantic validation, Docker Compose (PostgreSQL + Redis), Vue 3 + Vite + TypeScript + Tailwind CSS dark/light shell.
2. **Admin Panel & Data Entry**: Multi-section IPO staging/draft form, completeness scoring, approval workflow, IPO Explorer, Calendar, Watchlist, User Management, and Audit Logs.
3. **Financial Analysis & Valuation Engine**: Multi-year financial statements, explainable 0–100 Fundamental Quality Score, and theoretical Bearish/Base/Bullish valuation scenarios.
4. **Subscription Tracker, GMP Intelligence & Automation**: QIB/NII/Retail/Employee/Total tracking, Anchor allocations, source-level GMP stats, stale (`>12h`) and conflict (`>=15%` spread) detection, Celery + Redis beat task, Automation Control Centre, and deduplicated Notifications.
5. **Listing Prediction, Backtesting & Evaluation**: Immutable `PredictionRun` snapshots, Stage 4 post-listing actuals, Historical IPOs, MAE/RMSE/directional accuracy/interval coverage metrics, and ML-readiness gate.
6. **Research Reports, Document Parsing & QA**: JSON/Markdown IPO research dossier export, optional PyMuPDF RHP/DRHP text preview endpoint, and Pytest lifecycle test suite.

## Local Setup

### 1. Start Infrastructure (Optional if using SQLite)
```bash
docker compose up -d
```

### 2. Backend Setup & Tests
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
flask run --port 5000

# Run tests
pytest
```

### 3. Celery Worker & Beat (Optional)
```bash
cd backend
celery -A app.tasks.celery_app worker --loglevel=info
celery -A app.tasks.celery_app beat --loglevel=info
```

### 4. Frontend Setup & Build
```bash
cd frontend
npm install
npm run dev
npm run build
```

## Deploy to Vercel

This repository is pre-configured for Vercel (`vercel.json` + `api/index.py` + root `requirements.txt`):
1. Import the GitHub repo `https://github.com/shrey-1802/ipo_manag-` in Vercel.
2. Leave the build settings at defaults (Vercel reads `vercel.json` automatically).
3. Recommended environment variables:
   - `SECRET_KEY` — a strong random secret string.
   - `DATABASE_URL` — a managed PostgreSQL URL (e.g., Neon or Supabase) for persistent storage across serverless invocations. Without `DATABASE_URL`, it falls back to `/tmp/ipo_intelligence.db` (ephemeral SQLite).
   - `FLASK_ENV` — `production`.
4. Deploy! Frontend serves from `frontend/dist` and `/api/*` routes to the Flask serverless function.
