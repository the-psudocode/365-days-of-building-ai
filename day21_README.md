# Day 21 – Student Performance AI: FastAPI Backend & SQLite Persistence

## Overview

On Day 21 of the 365 Days of Building AI challenge, I upgraded Student Performance AI from a single-script Streamlit app into a three-layer architecture with a **FastAPI** backend and **SQLite** database so predictions persist across browser refreshes and server restarts.

## Architecture

```text
Streamlit Frontend (app.py)
        │  HTTP / JSON (requests)
        ▼
FastAPI Backend (backend.py)  ──►  ML Pipeline (models/student_performance_model.pkl)
        │  SQL queries
        ▼
SQLite Database (database.py -> data/predictions.db)
```

## Objectives

- Separate the user interface (`app.py`), ML inference API (`backend.py`), and database layer (`database.py`).
- Validate API inputs on the backend using Pydantic schemas.
- Replace temporary session-based prediction history (`st.session_state`) with persistent SQLite storage.
- Handle backend connection failures gracefully in Streamlit.

## What Was Built

### 1. SQLite Database Layer (`database.py`)

- Stores records in `data/predictions.db` inside a `predictions` table (`id`, `student_name`, `study_hours`, `attendance`, `previous_score`, `sleep_hours`, `assignment_completion`, `predicted_score`, `created_at`).
- Implemented `init_db()`, `save_prediction()`, `get_all_predictions()` (ordered newest first), and `clear_all_predictions()`.
- Uses parameterized `?` SQL queries to prevent SQL injection and `try/finally` blocks to close database connections cleanly.

### 2. FastAPI Backend (`backend.py`)

- Loads the trained Scikit-learn Ridge pipeline once at startup.
- Validates incoming prediction requests using `StudentInput` (Pydantic `BaseModel` with `Field` bounds).
- Implemented REST endpoints:
  - `GET /` — Health check.
  - `POST /predict` — Validates features, predicts and clamps score (`0–100`), saves to SQLite, and returns the saved record.
  - `GET /predictions` — Returns total count and all saved predictions from SQLite.
  - `DELETE /predictions` — Clears all saved prediction records.

### 3. Connected Streamlit Frontend (`app.py`)

- Removed direct `pickle` model loading and `st.session_state.prediction_history`.
- Connected **AI Prediction** to `POST /predict` via `requests.post(..., timeout=5)`.
- Added a shared `fetch_predictions()` helper calling `GET /predictions` for both **Dashboard -> Recent Predictions** and **Prediction History**.
- Connected **Clear Prediction History** to `DELETE /predictions`.
- Added `try/except RequestException` error handling when the backend is offline.

## How to Run Locally

Start the backend and frontend in two separate terminals inside `student-performance-predictor`:

**Terminal 1 (FastAPI Backend):**

```powershell
.\venv\Scripts\uvicorn.exe backend:app --reload
```

**Terminal 2 (Streamlit Frontend):**

```powershell
.\venv\Scripts\streamlit.exe run app.py
```

Interactive API docs are available at `http://127.0.0.1:8000/docs`.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Pydantic
- SQLite (`sqlite3`)
- Requests
- Streamlit
- Pandas
- Scikit-learn

## Concepts Learned

- Client–server architecture and separation of concerns
- REST API design (`GET`, `POST`, `DELETE`) and HTTP status codes (`200`, `400`, `422`)
- Backend data validation with Pydantic
- Persistent relational storage with SQLite and parameterized queries
- Handling API timeouts and connection errors in a frontend client

## Outcome

Transformed Student Performance AI into a full-stack ML application where predictions are served through a validated FastAPI REST API and permanently persisted in SQLite.

**Day 21 completed! 🚀**

_365 Days of Building AI – Learning by Building._
