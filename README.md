# Student Depression Analyser 🧠

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![Flask](https://img.shields.io/badge/flask-app-green)
![scikit-learn](https://img.shields.io/badge/scikit--learn-machine%20learning-orange)
![License](https://img.shields.io/badge/license-MIT-blue)

A machine learning-powered assessment application designed to predict and analyze the likelihood of depressive symptoms among students.

The application combines a modern, responsive web interface with a robust, calibrated Machine Learning pipeline trained on ~28,000 real-world records to identify high-risk indicators based on lifestyle, psychological, and demographic factors.

---

## ✨ Features

- **Accurate Predictions**: Employs an optimized Random Forest (or SVM/XGBoost) model capable of interpreting complex nonlinear lifestyle factors.
- **Data-Driven Indicators**: Accounts for 14 distinct features including Academic Pressure, CGPA, Study Satisfaction, Financial Stress, Sleep Duration, and Dietary Habits.
- **Custom Transformers**: Advanced data preprocessing pipelines to group ages and properly scale outliers.
- **Beautiful & Responsive UI**: Glassmorphic styling providing a modern and seamless user experience, accessible on desktop and mobile.
- **Real-Time Analysis**: Sends the user's data to a Flask backend, transforming forms on the fly via HTTP, and returning a health assessment within seconds.

---

## 🛠️ Technology Stack

- **Backend**: Python, Flask, Flask-CORS
- **Machine Learning**: `scikit-learn`, `pandas`, `numpy`, `xgboost`, `joblib`
- **Frontend**: Vanilla JavaScript (ES6+), HTML5, CSS3 

---

## 🚀 Getting Started

### Prerequisites

Ensure you have Python 3.8+ installed on your machine.

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/cout-arya/student-depression-analyser.git
   cd student-depression-analyser
   ```

2. **Create a virtual environment (Recommended):**
   ```bash
   python -m venv .venv
   # On Windows
   .venv\Scripts\activate 
   # On Mac/Linux
   source .venv/bin/activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

1. **Start the Flask server:**
   ```bash
   python app.py
   ```

2. **Open the web application:**
   Navigate your browser to: [http://localhost:5000](http://localhost:5000)

---

## 🧠 Model Pipeline Details

The server expects a specific set of features to be processed correctly. The current pipeline executes the following sequentially:
1. Replaces missing values via a SimpleImputer (means for numerics / most frequent for categoricals).
2. Uses Custom Transformers to cluster extreme continuous values (Age grouping).
3. Standardizes and One-Hot Encodes categorical data seamlessly.
4. Infers a prediction alongside probability.

---

## 📝 License

Distributed under the MIT License. Feel free to use and modify the code.

*Disclaimer: This tool is strictly for educational purposes and provides a predictive risk assessment, not a clinical diagnosis. Please contact a professional or counselor for genuine mental health concerns.*
