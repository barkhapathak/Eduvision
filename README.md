# 🚀 EduVision — AI-Powered Student Performance Prediction System

## 📌 Overview

EduVision is a Django-based Machine Learning web application designed to analyze and predict student academic performance using educational data.

The system uses attendance, periodical marks, and assignment scores to classify students into different performance categories and help teachers identify students who may need academic support.

## 🎯 Problem Statement

Educational institutions often face challenges in:
- Identifying students who are at academic risk.
- Monitoring student performance.
- Analyzing academic trends.
- Providing timely academic support.

EduVision addresses these challenges through data analysis and machine learning-based performance prediction.

## 💡 Key Features

### 🔮 Student Performance Prediction
- Predicts student performance using a trained Random Forest Classifier.
- Uses:
  - Attendance
  - Periodical Marks
  - Assignment Scores
- Classifies students into:
  - Excellent (HighPerformer)
  - Average (Safe)
  - Poor / At Risk (AtRisk)

### 📊 Data Analysis & Visualization
- Student performance distribution.
- Confusion matrix.
- Feature importance analysis.
- Performance insights.

### ⚖️ Machine Learning
Models explored:
- Logistic Regression
- Decision Tree
- Support Vector Machine (SVM)
- Random Forest

**Final selected model: Random Forest Classifier**

### 📈 Model Evaluation
- Dataset: 300 student records.
- Classes: 100 records per category.
- Training split: 80%.
- Testing split: 20%.
- Test accuracy: **90%**.

### 👨‍🏫 Teacher Dashboard
- Monitor student performance.
- Upload academic data.
- View student predictions.
- Identify students who need attention.

### 🎓 Student Dashboard
- View academic performance.
- Track performance indicators.
- Access feedback and suggestions.

## 🧠 Machine Learning Pipeline

1. **Data Collection:** Synthetic student academic dataset.
2. **Preprocessing:** Missing-value handling and numerical feature preparation.
3. **Model Training:** Random Forest Classifier trained using Scikit-learn.
4. **Model Evaluation:** Accuracy, precision, recall, F1-score, and confusion matrix.
5. **Model Persistence:** Trained model and label encoder saved using Joblib.
6. **Integration:** Trained model loaded into the Django application for predictions.

## 🛠️ Technologies Used

**Frontend**
- HTML
- CSS
- JavaScript

**Backend**
- Python
- Django

**Machine Learning & Data Analysis**
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Matplotlib

**Database**
- SQLite

## ▶️ How to Run the Project

### 1. Clone Repository

```bash
git clone https://github.com/barkhapathak/Eduvision.git
cd Eduvision
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install django pandas numpy scikit-learn joblib openpyxl
```

### 5. Run Migrations

```bash
python manage.py migrate
```

### 6. Start Development Server

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

### 7. Retrain the ML Model (Optional)

```bash
python train_model.py
```

## 📌 Project Status

The Random Forest model has been trained and integrated with the Django application. End-to-end validation of Excel uploads and prediction updates is still in progress.