# ❤️ Heart Disease Prediction System

A Machine Learning-based application that predicts the likelihood of heart disease using patient medical data. The system analyzes important health parameters and uses a trained model to assist in early risk detection.

---

## 📌 Project Overview

Heart disease is one of the leading causes of death worldwide. Early detection and timely treatment can significantly reduce health risks. This project develops a **Heart Disease Prediction System** using machine learning algorithms to analyze patient health data and predict the presence of heart disease.

The system uses features such as age, cholesterol level, blood pressure, and heart rate to determine whether a patient is likely to have heart disease.

---

## ⚙️ Technologies Used

- **Python**
- **Pandas** – Data manipulation
- **NumPy** – Numerical operations
- **Scikit-learn** – Machine learning algorithms
- **Streamlit** – Web application interface
- **Pickle** – Model serialization

---

## 📊 Dataset Information

The dataset used contains medical records of patients and includes several cardiovascular health indicators.

### Dataset Details

- **Total Records:** 1025
- **Input Features:** 13
- **Target Variable:** 1

### Features

| Feature | Description |
|------|------|
| age | Age of the patient |
| sex | Gender (1 = Male, 0 = Female) |
| cp | Chest pain type |
| trestbps | Resting blood pressure |
| chol | Cholesterol level |
| fbs | Fasting blood sugar (>120 mg/dl) |
| restecg | Resting ECG results |
| thalach | Maximum heart rate achieved |
| exang | Exercise induced angina |
| oldpeak | ST depression |
| slope | Slope of ST segment |
| ca | Number of major vessels |
| thal | Thalassemia |
| target | Heart disease (0 = No, 1 = Yes) |

---

## 🤖 Machine Learning Models Used

The following models were trained and compared:

- Logistic Regression
- Decision Tree
- Random Forest

After evaluating training and testing performance, **Random Forest** was selected as the final model due to its superior accuracy and generalization capability.

---

## 🧠 Project Workflow


Dataset Loading
↓
Data Preprocessing
↓
Feature Selection
↓
Train-Test Split
↓
Model Training
↓
Hyperparameter Tuning
↓
Model Evaluation
↓
Model Selection
↓
Model Deployment


---

## 📈 Model Evaluation Metrics

The model performance was evaluated using:

- Accuracy
- Confusion Matrix
- Precision
- Recall
- F1-score

These metrics ensure the reliability of the prediction system.

---

## 🖥️ Running the Project

### 1️⃣ Install Dependencies

```bash
pip install pandas numpy scikit-learn streamlit
2️⃣ Train the Model

Run the training script:

python train_model.py

This will generate the trained model file:

heart_disease_model.pkl
3️⃣ Run the Web Application

Start the Streamlit application:

streamlit run app.py

The application will open in your browser:

http://localhost:8501
📂 Project Structure
Heart-Disease-Prediction
│
├── heart.csv
├── train_model.py
├── app.py
├── heart_disease_model.pkl 
└── README.md
📊 Prediction Output

The system provides a binary prediction:

0 → No Heart Disease
1 → Heart Disease Detected

The application displays the result in a user-friendly message.

🚀 Future Improvements
Deploy the application on cloud platforms (AWS / Heroku)
Add patient history tracking
Improve model performance with advanced algorithms
Integrate real-time medical data
📚 References
UCI Machine Learning Repository
Scikit-learn Documentation
Healthcare Machine Learning Research Papers
