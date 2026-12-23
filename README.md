# IPO INTELLIGENCE

> **Research. Analyse. Predict. Understand the Market.**

An institutional-grade Indian IPO Research, Valuation, GMP Intelligence, Live Data Automation & Listing Prediction Platform.

## Architecture

- **Backend (`backend/`)**: Python 3, Flask, Flask-SQLAlchemy, Flask-Migrate, Pydantic, Flask-Limiter, Celery + Redis.
- **Frontend (`frontend/`)**: Vue 3, Vite, TypeScript, Pinia, Vue Router, Tailwind CSS, Lucide Icons.
- **Database**: PostgreSQL (via Docker Compose) with SQLite fallback for quick local development.

## Local Setup

### 1. Start Infrastructure (Optional if using SQLite)
```bash
docker compose up -d
```

### 2. Backend Setup
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
flask db upgrade
flask run --port 5000
```

### 3. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
