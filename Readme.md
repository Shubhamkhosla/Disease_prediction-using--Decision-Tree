# 🩺 Disease Risk Prediction System

A Machine Learning web application built using **Decision Tree Classifier** and **Streamlit** to predict whether a person is at **Low Risk** or **High Risk** of disease based on their health and lifestyle information.

---

## 📌 Features

- Predicts disease risk instantly
- User-friendly Streamlit interface
- Decision Tree Machine Learning model
- Label Encoding for Gender
- Easy to deploy on Streamlit Community Cloud

---

## 📂 Dataset Features

The model uses the following input features:

| Feature | Description |
|----------|-------------|
| Age | Age of the person |
| Gender | Male/Female |
| BMI | Body Mass Index |
| Daily Steps | Number of steps walked per day |
| Sleep Hours | Average sleeping hours |
| Water Intake | Daily water intake (Litres) |
| Calories Consumed | Daily calorie intake |
| Smoker | Yes/No |
| Alcohol | Yes/No |
| Resting Heart Rate | Heart rate while resting |
| Systolic BP | Systolic Blood Pressure |
| Diastolic BP | Diastolic Blood Pressure |
| Cholesterol | Cholesterol Level |
| Family History | Family history of disease |

Target Variable:

- Disease Risk
  - 0 → Low Risk
  - 1 → High Risk

---

## 🛠 Technologies Used

- Python
- Scikit-learn
- Streamlit
- NumPy
- Joblib

---

## 📁 Project Structure

```
Disease-Risk-Prediction/
│
├── app.py
├── decision_tree_model.pkl
├── gender_encoder.pkl
├── requirements.txt
├── README.md
└── dataset.csv
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/your-username/Disease-Risk-Prediction.git
```

Move into the project folder

```bash
cd Disease-Risk-Prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📊 Machine Learning Model

Algorithm Used:

- Decision Tree Classifier

Preprocessing:

- Label Encoding for Gender
- Feature Selection
- Train-Test Split

---

## 💻 Application

The user enters:

- Age
- Gender
- BMI
- Daily Steps
- Sleep Hours
- Water Intake
- Calories Consumed
- Smoker
- Alcohol Consumption
- Resting Heart Rate
- Blood Pressure
- Cholesterol
- Family History

The model predicts:

- ✅ Low Disease Risk
- ⚠️ High Disease Risk

---

---

## 📈 Future Improvements

- Random Forest implementation
- XGBoost model
- Probability score
- Feature importance visualization
- Health recommendations
- Deploy on AWS/Render

---

## ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub.