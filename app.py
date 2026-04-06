import os
import joblib
import pandas as pd
import numpy as np
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

# Import the custom transformer so joblib can load it
from transformers import AgeGroupTransformer

app = Flask(__name__, static_folder='frontend')
CORS(app)

# Load the entire Pipeline
try:
    model_pipeline = joblib.load('model.joblib')
    # If using ColumnTransformer, we should verify it handles missing columns or use placeholders
    print("Model pipeline loaded successfully.")
except Exception as e:
    print(f"Error loading model: {e}")
    model_pipeline = None

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory(app.static_folder, path)

@app.route('/api/predict', methods=['POST'])
def predict():
    if model_pipeline is None:
        return jsonify({'status': 'error', 'message': 'Model not loaded'}), 500
        
    try:
        data = request.json
        print("Received data:", data)
        
        # Convert incoming JSON to DataFrame
        # The data should correspond to the headers of student_depression_dataset.csv
        input_df = pd.DataFrame([data])

        # Feature normalization for robust prediction
        # ColumnTransformer expects the exact column names it was fitted on.
        # We handle any potential numeric strings here.
        numeric_cols = [
            'Age', 'Academic Pressure', 'CGPA', 
            'Study Satisfaction', 'Work/Study Hours', 
            'Financial Stress'
        ]
        
        for col in numeric_cols:
            if col in input_df.columns:
                input_df[col] = pd.to_numeric(input_df[col], errors='coerce')
            else:
                input_df[col] = np.nan # Pipeline SimpleImputer will handle this

        # Important: ColumnTransformer is fitted on the full DataFrame columns (excluding id and Depression).
        # We should ensure the expected column ordering and presence.
        expected_features = [
            'Gender', 'Age', 'City', 'Profession', 'Academic Pressure', 
            'CGPA', 'Study Satisfaction',  
            'Sleep Duration', 'Dietary Habits', 'Degree', 
            'Have you ever had suicidal thoughts ?', 'Work/Study Hours', 
            'Financial Stress', 'Family History of Mental Illness'
        ]
        
        # Ensure all columns exist, even if as NaNs
        for col in expected_features:
            if col not in input_df.columns:
                input_df[col] = np.nan
        
        # Slice to ensure correct ordering (critical for some scikit-learn versions)
        input_df = input_df[expected_features]

        # Predict using the full pipeline
        # The and transformers within the pipeline will handle the rest.
        prediction = model_pipeline.predict(input_df)[0]
        
        # Get probability if available
        probability = None
        if hasattr(model_pipeline, 'predict_proba'):
            probs = model_pipeline.predict_proba(input_df)[0]
            probability = float(probs.max())

        return jsonify({
            'status': 'success',
            'prediction': int(prediction),
            'probability': probability
        })

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
