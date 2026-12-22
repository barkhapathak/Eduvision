
import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Project folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Dataset path
DATASET_PATH = os.path.join(BASE_DIR, "..", "dataset.csv")

# Model folder
MODEL_DIR = os.path.join(BASE_DIR, "accounts", "ml_models")
os.makedirs(MODEL_DIR, exist_ok=True)

# Load dataset
df = pd.read_csv(DATASET_PATH)

print("Dataset loaded:", df.shape)

# Required columns
required_columns = [
    "attendance",
    "periodical",
    "assignment",
    "label"
]

if not all(col in df.columns for col in required_columns):
    raise ValueError("Dataset columns are incorrect!")

df = df[required_columns].dropna().copy()

# Clean numerical data
features = ["attendance", "periodical", "assignment"]

for col in features:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna()

for col in features:
    df[col] = df[col].clip(0, 100)

# Input and target
X = df[features]
y = df["label"].astype(str)

# Encode labels
encoder = LabelEncoder()
y_encoded = encoder.fit_transform(y)

print("Labels:", encoder.classes_)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_encoded,
    test_size=0.20,
    random_state=42,
    stratify=y_encoded
)

# Random Forest model
rf_model = RandomForestClassifier(
    n_estimators=300,
    max_depth=6,
    min_samples_split=5,
    class_weight="balanced",
    random_state=42
)

# Train
rf_model.fit(X_train, y_train)

# Evaluate
predictions = rf_model.predict(X_test)

print("\nAccuracy:", accuracy_score(y_test, predictions))
print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    target_names=encoder.classes_
))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

# Save model and encoder
joblib.dump(
    rf_model,
    os.path.join(MODEL_DIR, "student_model.pkl")
)

joblib.dump(
    encoder,
    os.path.join(MODEL_DIR, "label_encoder.pkl")
)

print("\nModel Saved Successfully!")
print("Model type:", type(rf_model).__name__)
print("Model location:", MODEL_DIR)
