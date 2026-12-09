import pandas as pd
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
import pickle
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import matplotlib.pyplot as plt

# Load training datasets

X_train = pd.read_csv("data/X_train.csv")
y_train = pd.read_csv("data/y_train.csv")

print("Training Features:")
print(X_train.head())

print("\nTraining Target:")
print(y_train.head())

print("\nTraining Data Shape:", X_train.shape)
print("Target Data Shape:", y_train.shape)

# Convert target into a 1D array
y_train = y_train.squeeze()

# Create the Linear Regression model
model = LinearRegression()

# Train the model
model.fit(X_train, y_train)

# Perform 5-Fold Cross-Validation

cv_scores = cross_val_score(
    model,
    X_train,
    y_train,
    cv=5,
    scoring="r2"
)

print("\nCross-Validation R2 Scores:")
print(cv_scores)

print("Average Cross-Validation R2:", cv_scores.mean())

print("\nModel training completed successfully!")

# Display model coefficients

print("\nModel Intercept:")
print(model.intercept_)

print("\nModel Coefficients:")

for feature, coefficient in zip(X_train.columns, model.coef_):
    print(feature, ":", coefficient)

# Load testing data
X_test = pd.read_csv("data/X_test.csv")
y_test = pd.read_csv("data/y_test.csv")

# Convert target into 1D array
y_test = y_test.squeeze()

# Evaluate performance on training data
train_predictions = model.predict(X_train)

train_r2 = r2_score(y_train, train_predictions)

print("\nTraining Performance:")
print("Training R2 Score:", train_r2)

# Make predictions
predictions = model.predict(X_test)

# Compare actual and predicted scores
results = pd.DataFrame({
    "Actual Score": y_test,
    "Predicted Score": predictions
})

print("\nModel Predictions:")
print(results)

plt.figure(figsize=(8, 5))

plt.scatter(y_test, predictions)

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    linestyle="--"
)

plt.xlabel("Actual Scores")
plt.ylabel("Predicted Scores")
plt.title("Actual vs Predicted Student Scores")

plt.show()

mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("\nModel Evaluation:")
print("Mean Absolute Error:", mae)
print("Mean Squared Error:", mse)
print("R2 Score:", r2)

# Compare with Ridge Regression (handles multicollinearity)
ridge_model = make_pipeline(StandardScaler(), Ridge(alpha=1.0))

ridge_cv = cross_val_score(ridge_model, X_train, y_train, cv=5, scoring="r2")
ridge_model.fit(X_train, y_train)
ridge_predictions = ridge_model.predict(X_test)

print("\n--- Ridge Regression Comparison ---")
print("Ridge Avg CV R2:", ridge_cv.mean())
print("Ridge Test MAE:", mean_absolute_error(y_test, ridge_predictions))
print("Ridge Test R2:", r2_score(y_test, ridge_predictions))
print("Ridge Standardized Coefficients:")
for feature, coef in zip(X_train.columns, ridge_model.named_steps["ridge"].coef_):
    print(f"  {feature}: {coef:.4f}")

# Save the improved Ridge pipeline model
with open("models/student_performance_model.pkl", "wb") as file:
    pickle.dump(ridge_model, file)

print("\nImproved Ridge model saved successfully!")

print("\nModel saved successfully!")