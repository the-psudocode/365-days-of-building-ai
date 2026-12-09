# Day 20 – Student Performance AI: Dashboard Redesign & Model Evaluation

## Overview

On Day 20 of the 365 Days of Building AI challenge, I redesigned the main Student Performance AI dashboard into a user-facing **Student Performance Overview** and performed a deeper statistical evaluation of the regression model, uncovering multicollinearity and improving generalization with Ridge Regression.

## Objectives

- Redesign the main dashboard for teachers and students rather than developer progress logs.
- Add academic overview metrics, performance distribution, student records, recent session predictions, and interactive quick actions.
- Keep technical diagnostics in training scripts rather than cluttering the user-facing interface.
- Evaluate the regression model using training, 5-fold cross-validation, and test metrics.
- Diagnose multicollinearity using a correlation matrix and Variance Inflation Factor (VIF).
- Improve model stability using feature scaling and Ridge regularization inside a Scikit-learn Pipeline.

## Features & Improvements Implemented

### 1. Student Performance Overview Dashboard (`app.py`)

Replaced the old development status dashboard with a product-focused overview:

- **Key Academic Metrics:** Total Students, Average Score, High Performers (`>= 80`), and Needs Attention (`< 50`).
- **Performance Distribution:** Bar chart grouping students into `High (80–100)`, `Average (50–79)`, and `Needs Attention (<50)`.
- **Student Performance Records:** Clean summary table of dataset records.
- **Recent Predictions:** Displays up to the last 5 predictions from the active session (newest first) with an empty-state guide.
- **Interactive Quick Actions:** Direct navigation buttons to **Student Analysis**, **AI Prediction**, and **Prediction History** using `st.session_state` and `st.rerun()`.
- **Clean Sidebar:** Replaced developer challenge banners with a product-focused caption.

### 2. Multicollinearity & Model Evaluation (`create_dataset.py` & `train_model.py`)

- Added full feature correlation analysis and **Variance Inflation Factor (VIF)** checks in `create_dataset.py`.
- Added **5-fold cross-validation**, **training $R^2$**, **Actual vs. Predicted** visualization, and coefficient inspection in `train_model.py`.

## Model Evaluation & Key Findings

### Multicollinearity Diagnosis (VIF)

Because the synthetic dataset features move together closely (`attendance` vs. `assignment_completion` correlation = `1.00`), VIF values were very high:

- `study_hours`: `35.06`
- `attendance`: `222.18`
- `previous_score`: `61.96`
- `sleep_hours`: `8.26`
- `assignment_completion`: `178.26`

This caused plain `LinearRegression` to assign negative coefficients to `attendance` (`-0.3570`) and `sleep_hours` (`-0.2308`) despite strong positive individual correlations with `final_score`.

### Baseline vs. Ridge Pipeline Comparison

| Metric                      | LinearRegression | Ridge (`alpha=1.0` + `StandardScaler`) |
| :-------------------------- | :--------------: | :------------------------------------: |
| **Average 5-Fold CV $R^2$** |     `0.9870`     |                `0.9690`                |
| **Test MAE**                |     `2.136`      |                `1.778`                 |
| **Test $R^2$**              |     `0.9782`     |                `0.9912`                |

Standardizing features and applying L2 regularization (`make_pipeline(StandardScaler(), Ridge(alpha=1.0))`) resolved all negative coefficients—producing positive standardized weights (`assignment_completion: 5.4826`, `previous_score: 5.4271`, `attendance: 4.6629`, `study_hours: 3.7959`, `sleep_hours: 1.2376`)—and reduced test MAE from `2.136` to `1.778`.

## Technologies Used

- Python
- Streamlit
- Pandas
- Matplotlib
- Scikit-learn (`LinearRegression`, `Ridge`, `StandardScaler`, `Pipeline`, `cross_val_score`)
- Statsmodels (`variance_inflation_factor`)
- Pickle

## Concepts Learned

- Product-first UI design (separating end-user features from engineering diagnostics)
- Streamlit top-to-bottom execution and `st.rerun()`
- Multicollinearity and Variance Inflation Factor (VIF)
- Overfitting, generalization, and the bias–variance trade-off
- Feature scaling and preventing data leakage with `sklearn.pipeline.make_pipeline`
- L2 regularization with `Ridge` Regression

## Important Note

The dataset remains a small synthetic dataset of 20 records (16 training, 4 testing). Even with improved regularization, these metrics are for educational learning and do not represent real-world predictive validity.

## Outcome

Successfully redesigned the Student Performance AI dashboard into a clean academic overview and upgraded the saved model pipeline to handle multicollinearity and generalize better on the test set.

**Day 20 completed! 🚀**

_365 Days of Building AI – Learning by Building._
