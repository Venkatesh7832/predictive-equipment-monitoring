# ============================================
# Predictive Equipment Health Monitoring System
# train_model.py
# ============================================

# ---------- Import Libraries ----------
import pandas as pd
import matplotlib.pyplot as plt
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# ---------- Load Dataset ----------
print("Loading dataset...")

df = pd.read_csv("data/equipment_data.csv")

print("\nDataset Preview:")
print(df.head())

print("\nDataset Information:")
print(df.info())

# ---------- Data Cleaning ----------
print("\nChecking Missing Values:")
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Fill missing numeric values
df.fillna(df.mean(numeric_only=True), inplace=True)

print("\nData cleaning completed!")

# ---------- Exploratory Data Analysis (EDA) ----------

# Air Temperature Distribution
plt.figure(figsize=(8, 5))

df['air_temperature'].hist(bins=20)

plt.title("Air Temperature Distribution")
plt.xlabel("Air Temperature")
plt.ylabel("Frequency")

plt.show()

# Failure Count
plt.figure(figsize=(6, 4))

df['failure'].value_counts().plot(kind='bar')

plt.title("Failure vs Healthy Machines")
plt.xlabel("Failure")
plt.ylabel("Count")

plt.show()

# ---------- Feature Selection ----------

X = df[
    [
        'air_temperature',
        'process_temperature',
        'rpm',
        'torque',
        'tool_wear'
    ]
]

y = df['failure']

print("\nFeatures Selected Successfully!")

# ---------- Train-Test Split ----------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTrain-Test Split Completed!")

# ---------- Train Machine Learning Model ----------

print("\nTraining Random Forest Model...")

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

print("Model Training Completed!")

# ---------- Model Prediction ----------

predictions = model.predict(X_test)

# ---------- Model Evaluation ----------

accuracy = accuracy_score(y_test, predictions)

print("\nModel Accuracy:")
print(accuracy)

print("\nClassification Report:")
print(classification_report(y_test, predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

# ---------- Feature Importance ----------

importance = pd.DataFrame({
    'Feature': X.columns,
    'Importance': model.feature_importances_
})

importance = importance.sort_values(
    by='Importance',
    ascending=False
)

print("\nFeature Importance:")
print(importance)

# ---------- Save Trained Model ----------

joblib.dump(
    model,
    "models/failure_model.pkl"
)

print("\nModel saved successfully!")
print("Location: models/failure_model.pkl")

# ---------- Final Message ----------

print("\n===================================")
print("Predictive Maintenance Model Ready!")
print("===================================")