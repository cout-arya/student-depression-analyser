import pandas as pd
import numpy as np
import joblib
import warnings
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

# Custom Transformer
from transformers import AgeGroupTransformer

# Models
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import LinearSVC
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.calibration import CalibratedClassifierCV

# Ignore warnings
warnings.filterwarnings('ignore')

def train_and_evaluate():
    file_path = 'student_depression_dataset.csv'
    print(f"Loading dataset from {file_path}...")
    df = pd.read_csv(file_path)

    # Cleaning
    if 'id' in df.columns:
        df = df.drop('id', axis=1)
    df.columns = [col.strip() for col in df.columns]

    # Target: Depression
    if df['Depression'].dtype == 'object':
        df['Depression'] = df['Depression'].replace({'Yes': 1, 'No': 0})
    df['Depression'] = pd.to_numeric(df['Depression'], errors='coerce').fillna(0).astype(int)

    # Force numerical columns to numeric type
    numerical_expected = [
        'Age', 'Academic Pressure', 'CGPA', 
        'Study Satisfaction', 'Work/Study Hours', 
        'Financial Stress'
    ]
    for col in numerical_expected:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')

    # Clean object columns by stripping whitespace and single quotes
    for col in df.select_dtypes(include=['object']).columns:
        if col != 'Depression':
            df[col] = df[col].apply(lambda x: str(x).strip(" '\"") if pd.notnull(x) else x)

    X = df.drop('Depression', axis=1)
    y = df['Depression']

    numerical_cols = X.select_dtypes(include=['int64', 'float64']).columns.tolist()
    categorical_cols = X.select_dtypes(include=['object']).columns.tolist()

    # Preprocessing
    numerical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='mean')),
        ('scaler', StandardScaler())
    ])

    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('onehot', OneHotEncoder(handle_unknown='ignore', sparse_output=False))
    ])

    age_eng = Pipeline(steps=[
        ('age_grouper', AgeGroupTransformer()),
        ('onehot', OneHotEncoder(handle_unknown='ignore', sparse_output=False))
    ])

    preprocessor = ColumnTransformer(transformers=[
        ('num', numerical_transformer, numerical_cols),
        ('cat', categorical_transformer, categorical_cols),
        ('age_eng', age_eng, ['Age'])
    ])

    linear_svc = LinearSVC(random_state=42, max_iter=2000, class_weight='balanced')
    calibrated_svc = CalibratedClassifierCV(linear_svc)

    models = {
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced'),
        'SVM': calibrated_svc,
        'Logistic Regression': LogisticRegression(max_iter=2000, random_state=42, class_weight='balanced'),
        'XGBoost': XGBClassifier(n_estimators=100, random_state=42, eval_metric='logloss')
    }

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    best_model = None
    best_accuracy = 0
    best_name = ""

    for name, clf in models.items():
        print(f"\nTraining {name}...")
        pipeline = Pipeline(steps=[('preprocessor', preprocessor), ('classifier', clf)])
        pipeline.fit(X_train, y_train)
        y_pred = pipeline.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        print(f"{name} Accuracy: {acc:.4f}")
        print(classification_report(y_test, y_pred))
        
        if acc > best_accuracy:
            best_accuracy = acc
            best_model = pipeline
            best_name = name

    print(f"\nWINNER: {best_name} with {best_accuracy:.4f}")
    joblib.dump(best_model, 'model.joblib')
    print("Best pipeline saved to model.joblib")

if __name__ == "__main__":
    train_and_evaluate()
