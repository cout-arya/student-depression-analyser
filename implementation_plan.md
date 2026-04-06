# Student Depression Detection System

This plan outlines the steps needed to fix bugs in the original Machine Learning training script, train the model, and build a complete web application (backend and frontend) to interact with the model seamlessly.

## User Review Required
> [!IMPORTANT]
> This plan proposes introducing a FastAPI/Express or Flask backend API to serve the ML model and a modern front-end application to allow users to input data and receive depression likelihood predictions. Please review the chosen technology stack below and confirm if you want to proceed.

## Proposed Changes

### 1. Fix ML Script Bugs
The current `studentDepressionCalc.ipynb`/`studentDepressionCalc.py` has several bugs preventing it from running successfully locally:
- **File path error**: Changes `/content/sample_data/student_depression_dataset.csv` to simply `student_depression_dataset.csv`.
- **Google Colab Dependencies**: Removes `from google.colab import drive` and mounting commands since we are running locally.
- **Indentation Errors**: Fixes the loop indentation for `GridSearchCV` and `RandomizedSearchCV` models so they train dynamically across all algorithms.
- **Save the Model**: Updates the script to export the trained model and preprocessor (e.g., `model.pkl`) using `joblib`.

#### [MODIFY] `studentDepressionCalc.py`

### 2. Backend API
We need a simple backend to load the trained model and serve predictions via HTTP so the website can use it.
- **Stack**: Python FastAPI or Flask (Flask is recommended for simplicity when serving Scikit-Learn pipelines).
- **Features**: A single POST endpoint `/api/predict` that accepts JSON student attributes, applies the model, and returns a JSON response with the prediction.

#### [NEW] `app.py`
#### [NEW] `requirements.txt`

### 3. Modern Web Interface (Frontend)
Based on your request, we will build a beautiful, modern, and engaging website.
- **Stack**: React or Vanilla HTML/CSS/JS with a highly aesthetic UI. I recommend building a clean vanilla JS solution combined with modern CSS design tokens using Glassmorphism, smooth animations, and a responsive layout to ensure visual excellence.
- **Features**:
  - A responsive form to collect attributes (Age, Gender, Sleep Duration, Dietary Habits, Academic Pressure, CGPA, Family History, etc.).
  - Real-time result rendering.

#### [NEW] `frontend/index.html`
#### [NEW] `frontend/index.css`
#### [NEW] `frontend/main.js`

## Open Questions
> [!NOTE]
> 1. Would you prefer a specific technology stack for the frontend (e.g., React/Vite vs. Vanilla JS)? 
> 2. Should we deploy the trained application or keep the scope strictly to local testing and verification?
> 3. Does the suggested design aesthetic (glassmorphism/dark mode/vibrant gradients) align with your preference?

## Verification Plan

### Automated Tests
- Run `python studentDepressionCalc.py` to ensure it completes without throwing Colab/Path/Indentation errors and saves the `.joblib` model.
- Run `python app.py` to start the backend and test the prediction endpoint.

### Manual Verification
- Start the UI locally.
- Fill out the form with dummy student metrics.
- Verify the backend receives the data and UI displays the predicted status gracefully.
