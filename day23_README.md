# Day 23 – Student Performance AI: Automated Testing & Production Readiness

## Overview

On Day 23 of the 365 Days of Building AI challenge, I added automated backend and database testing using **pytest** and **FastAPI TestClient**, pinned reproducible dependencies in `requirements.txt`, and moved the frontend API URL to environment-based configuration.

## Objectives

- Replace manual API testing with repeatable automated tests.
- Isolate tests from the production SQLite database (`data/predictions.db`).
- Pin direct project dependencies in `requirements.txt` for reproducibility.
- Make `API_BASE_URL` configurable via environment variables (`os.getenv`).

## What Was Built

### 1. Isolated Automated Test Suite (`test_backend.py`)

Implemented 5 automated tests covering endpoints, ML output bounds, validation, and SQLite CRUD:

| Test                                     | What It Verifies                                                                     |
| :--------------------------------------- | :----------------------------------------------------------------------------------- |
| `test_health_check`                      | `GET /` returns HTTP `200` and `"status": "ok"`                                      |
| `test_predict_and_persist`               | `POST /predict` trims whitespace, returns a score in `0–100`, and saves to SQLite    |
| `test_predict_invalid_range_returns_422` | Out-of-range inputs (e.g., `attendance = 150`) fail with `422` without writing to DB |
| `test_predict_blank_name_returns_400`    | Whitespace-only names fail with `400`                                                |
| `test_clear_predictions`                 | `GET /predictions` returns newest first and `DELETE /predictions` clears records     |

- Uses `pytest`'s `tmp_path` and `monkeypatch` fixtures to redirect `database.DB_PATH` to a temporary SQLite database per test so real user data is never touched.

### 2. Reproducible Dependencies (`requirements.txt`)

Pinned direct dependencies (`streamlit`, `fastapi`, `uvicorn`, `pydantic`, `requests`, `pandas`, `scikit-learn`, `matplotlib`, `statsmodels`, `pytest`, `httpx`) so anyone cloning the repository can install the exact environment via `pip install -r requirements.txt`.

### 3. Environment Configuration & Git Hygiene

- Updated `app.py` to read `API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000")` for local and cloud deployment readiness.
- Added `.pytest_cache/` to `.gitignore`.

## How to Run Tests

```powershell
cd student-performance-predictor
.\venv\Scripts\pytest.exe -v
```

Result: **5 passed**.

## Concepts Learned

- Automated API testing with `pytest` and FastAPI `TestClient`
- Test isolation with `tmp_path` and `monkeypatch`
- Happy-path, boundary (`422`), and business-logic (`400`) testing
- Pinning direct dependencies vs. transitive `pip freeze` clutter
- Environment-based configuration (`os.getenv`)

## Outcome

Added a fast, isolated automated test suite and production-ready packaging to Student Performance AI.

**Day 23 completed! 🚀**

_365 Days of Building AI – Learning by Building._
