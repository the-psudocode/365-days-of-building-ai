# Day 22 – Student Performance AI: Full-Stack Integration & UX Polish

## Overview

On Day 22 of the 365 Days of Building AI challenge, I finalized, tested, and polished the end-to-end integration between the **Streamlit** frontend, **FastAPI** backend, **Scikit-learn** Ridge pipeline, and **SQLite** database in **Student Performance AI**.

The focus today was verifying the complete client–server workflow, improving user-facing error handling, and documenting the full-stack architecture clearly.

## System Architecture

**FastAPI (`backend.py`)** acts as the central coordinator between the user interface, ML inference, and persistent storage:

```text
User (Browser)
     │
     ▼
Streamlit Frontend (app.py)
     │  HTTP + JSON (requests, timeout=5s)
     ▼
FastAPI Backend (backend.py)
     ├──► Pydantic Validation (StudentInput schema)
     ├──► ML Inference (models/student_performance_model.pkl)
     └──► SQLite Layer (database.py -> data/predictions.db)
```

## Integrated API Endpoints

| Method   | Endpoint       | Purpose                                                              |
| :------- | :------------- | :------------------------------------------------------------------- |
| `GET`    | `/`            | API health check                                                     |
| `POST`   | `/predict`     | Validate student inputs, predict score (`0–100`), and save to SQLite |
| `GET`    | `/predictions` | Fetch all saved predictions (newest first)                           |
| `DELETE` | `/predictions` | Clear saved prediction history                                       |

### Example `POST /predict` Request Body

```json
{
  "student_name": "Aarav",
  "study_hours": 6.0,
  "attendance": 85.0,
  "previous_score": 75.0,
  "sleep_hours": 7.0,
  "assignment_completion": 88.0
}
```

## Key Improvements Verified Today

- **Frontend–Backend Separation:** `app.py` communicates purely over HTTP (`requests`) without loading `.pkl` files or writing SQL directly.
- **Persistent Dashboard & History:** Both **Dashboard → Recent Predictions** and **Prediction History** load live records from SQLite (`data/predictions.db`) and survive browser refreshes and server restarts.
- **User-Friendly Error Handling:** Replaced technical backend warnings on the Dashboard with a clean user-facing fallback message (`"Recent predictions are temporarily unavailable. Please try again shortly."`) when the API is unreachable.
- **Input & Output Safety:** Pydantic enforces valid feature ranges (`study_hours` and `sleep_hours` in `0–24`; percentages/scores in `0–100`), and predictions are clamped to `0–100`.

## Project Structure

```text
student-performance-predictor/
├── app.py                  # Streamlit frontend (UI & HTTP client)
├── backend.py              # FastAPI server & ML inference endpoints
├── database.py             # SQLite connection & CRUD helpers
├── train_model.py          # Model training & Ridge pipeline export
├── data/
│   ├── student_data.csv    # Training/analytics dataset (20 records)
│   └── predictions.db      # Auto-created SQLite database (gitignored)
└── models/
    └── student_performance_model.pkl
```

## How to Run Locally

Open **two terminals** inside `student-performance-predictor`:

**Terminal 1 — Start FastAPI Backend:**

```powershell
.\venv\Scripts\uvicorn.exe backend:app --reload
```

**Terminal 2 — Start Streamlit Frontend:**

```powershell
.\venv\Scripts\streamlit.exe run app.py
```

- Streamlit UI: `http://localhost:8501`
- FastAPI Swagger Docs: `http://127.0.0.1:8000/docs`

## Technologies Used

- **Python** — Core language
- **Streamlit** — Frontend UI & analytics dashboard
- **FastAPI & Uvicorn** — REST API & ASGI server
- **Pydantic** — Request validation
- **SQLite (`sqlite3`)** — Persistent relational storage
- **Requests** — Frontend-to-backend HTTP communication
- **Pandas & Scikit-learn** — Data handling & Ridge regression pipeline

## Concepts Reinforced

- Designing clean three-tier client–server ML applications
- Separating user-facing UX messages from internal backend diagnostics
- Documenting API contracts, architecture, and reproducible run steps

## Outcome

Verified and documented a complete, persistent full-stack Machine Learning application connecting Streamlit, FastAPI, Scikit-learn, and SQLite.

**Day 22 completed! 🚀**

_365 Days of Building AI – Learning by Building._
