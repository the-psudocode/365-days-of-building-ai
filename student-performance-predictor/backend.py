import pickle
from pathlib import Path

import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from database import (
    clear_all_predictions,
    get_all_predictions,
    init_db,
    save_prediction,
)

# 1. Load the trained ML pipeline once at startup
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "student_performance_model.pkl"

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

# 2. Ensure SQLite database and table exist
init_db()

# 3. Create the FastAPI app
app = FastAPI(
    title="Student Performance AI API",
    description="Backend API for predicting student final scores and storing prediction history.",
    version="1.0.0"
)


# 4. Define input schema with validation rules
class StudentInput(BaseModel):
    student_name: str = Field(..., min_length=1, description="Student's name")
    study_hours: float = Field(..., ge=0.0, le=24.0, description="Daily study hours (0–24)")
    attendance: float = Field(..., ge=0.0, le=100.0, description="Attendance percentage (0–100)")
    previous_score: float = Field(..., ge=0.0, le=100.0, description="Previous exam score (0–100)")
    sleep_hours: float = Field(..., ge=0.0, le=24.0, description="Daily sleep hours (0–24)")
    assignment_completion: float = Field(..., ge=0.0, le=100.0, description="Assignment completion % (0–100)")


@app.get("/")
def health_check():
    """Verify that the API server is running."""
    return {
        "status": "ok",
        "message": "Student Performance AI API is running"
    }


@app.post("/predict")
def predict_score(student: StudentInput):
    """Validate student features, predict score, and save to SQLite."""
    clean_name = student.student_name.strip()
    if not clean_name:
        raise HTTPException(status_code=400, detail="Student name cannot be blank.")

    student_data = pd.DataFrame([{
        "study_hours": student.study_hours,
        "attendance": student.attendance,
        "previous_score": student.previous_score,
        "sleep_hours": student.sleep_hours,
        "assignment_completion": student.assignment_completion
    }])

    raw_prediction = float(model.predict(student_data)[0])
    predicted_score = round(max(0.0, min(100.0, raw_prediction)), 2)

    saved_record = save_prediction(
        student_name=clean_name,
        study_hours=student.study_hours,
        attendance=student.attendance,
        previous_score=student.previous_score,
        sleep_hours=student.sleep_hours,
        assignment_completion=student.assignment_completion,
        predicted_score=predicted_score,
    )

    return saved_record


@app.get("/predictions")
def list_predictions():
    """Return all saved predictions from SQLite."""
    records = get_all_predictions()
    return {
        "count": len(records),
        "predictions": records
    }


@app.delete("/predictions")
def delete_predictions():
    """Clear all saved predictions from SQLite."""
    clear_all_predictions()
    return {
        "message": "Prediction history cleared."
    }