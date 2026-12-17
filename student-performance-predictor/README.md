# 🎓 Student Performance AI

A full-stack Machine Learning web application that analyzes student academic indicators, predicts expected final examination scores, and persists prediction history using **Streamlit**, **FastAPI**, **Scikit-learn**, and **SQLite**.

Built as **Project 01** of the **365 Days of Building AI** engineering journey (Days 12–24).

---

## System Architecture

```text
User (Browser)
     │
     ▼
Streamlit Frontend (app.py)
     │  HTTP + JSON (requests, timeout=5s)
     ▼
FastAPI Backend (backend.py)
     ├──► Pydantic Validation (StudentInput)
     ├──► ML Inference (models/student_performance_model.pkl)
     └──► SQLite Persistence (database.py -> data/predictions.db)
```

---

## Key Features

- **Student Performance Overview (Dashboard):** Displays KPI metrics (total students, average score, high performers `>= 80`, students needing attention `< 50`), performance distribution chart, student dataset table, recent database predictions, and interactive quick-navigation buttons.
- **Student Analysis:** Explores feature relationships with Matplotlib scatter plots, score histogram, automatic insights, and Pearson correlations.
- **AI Score Prediction:** Predicts `final_score` from 5 academic/lifestyle inputs (`study_hours`, `attendance`, `previous_score`, `sleep_hours`, `assignment_completion`) via the FastAPI backend and saves results to SQLite.
- **Persistent Prediction History:** View and clear stored predictions backed by SQLite across browser refreshes and server restarts.
- **Automated Test Suite:** Isolated `pytest` + `TestClient` tests covering endpoints, Pydantic/business-logic validation, ML score bounds (`0–100`), ordering, and DB cleanup.

---

## Model Evaluation & Engineering Notes

- **Dataset:** 20 synthetic student records (`16` training / `4` test) in `data/student_data.csv`.
- **Multicollinearity Diagnosis:** Variance Inflation Factor (VIF) analysis in `create_dataset.py` exposed severe multicollinearity (`attendance` VIF = `222.18`, `assignment_completion` VIF = `178.26`), causing plain `LinearRegression` to assign negative weights to `attendance` (`-0.3570`) and `sleep_hours` (`-0.2308`).
- **Model Upgrade:** Wrapping `StandardScaler()` + `Ridge(alpha=1.0)` inside a Scikit-learn `Pipeline` (`train_model.py`) restored positive standardized coefficients across all 5 features and improved test-set accuracy:

| Model                                 | Avg 5-Fold CV $R^2$ |  Test MAE   |  Test $R^2$  |
| :------------------------------------ | :-----------------: | :---------: | :----------: |
| `LinearRegression` (Baseline)         |      `0.9870`       |   `2.136`   |   `0.9782`   |
| `StandardScaler` + `Ridge(alpha=1.0)` |      `0.9690`       | **`1.778`** | **`0.9912`** |

> **Scope & Limitations:** Trained on a small synthetic dataset of 20 records for educational engineering practice; predictions are not valid for real-world academic grading or placement decisions.

---

## API Endpoints

| Method   | Endpoint       | Description                                                   |
| :------- | :------------- | :------------------------------------------------------------ |
| `GET`    | `/`            | Health check                                                  |
| `POST`   | `/predict`     | Validate inputs, predict score (`0–100`), and store in SQLite |
| `GET`    | `/predictions` | Retrieve all saved predictions (newest first)                 |
| `DELETE` | `/predictions` | Clear saved prediction history                                |

Interactive API docs (Swagger UI): `http://127.0.0.1:8000/docs`

---

## Project Structure

```text
student-performance-predictor/
├── app.py                  # Streamlit frontend (HTTP client & analytics UI)
├── backend.py              # FastAPI REST API & ML inference
├── database.py             # SQLite persistence layer
├── test_backend.py         # Isolated pytest API & DB tests
├── train_model.py          # Model training, CV & Ridge pipeline export
├── prepare_data.py         # Train/test split script
├── create_dataset.py       # Synthetic dataset generation & VIF checks
├── analyze_data.py         # Exploratory data analysis script
├── requirements.txt        # Pinned dependencies
├── data/
│   ├── student_data.csv    # 20-record synthetic dataset
│   └── X_train.csv, X_test.csv, y_train.csv, y_test.csv
└── models/
    └── student_performance_model.pkl
```

---

## Local Setup & Run Guide (Windows PowerShell)

### 1. Create & activate virtual environment

```powershell
cd student-performance-predictor
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Run automated tests

```powershell
.\venv\Scripts\pytest.exe -v
```

### 3. Start Backend & Frontend (two terminals)

**Terminal 1 — FastAPI Backend:**

```powershell
.\venv\Scripts\uvicorn.exe backend:app --reload
```

**Terminal 2 — Streamlit Frontend:**

```powershell
.\venv\Scripts\streamlit.exe run app.py
```

_(Optional: set `API_BASE_URL` environment variable if pointing the frontend to a non-default backend URL.)_

---

## Tech Stack

Python • Streamlit • FastAPI • Uvicorn • Pydantic • SQLite • Scikit-learn • Pandas • Matplotlib • Statsmodels • Pytest • Requests
