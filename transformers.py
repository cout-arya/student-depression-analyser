import pandas as pd
import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin

class AgeGroupTransformer(BaseEstimator, TransformerMixin):
    def fit(self, X, y=None):
        return self
    
    def transform(self, X):
        X_copy = X.copy()
        # Age should be at X_copy.columns[0] if passed as ['Age'] to ColumnTransformer
        # But to be safe, let's handle both DataFrame and Array-like
        if isinstance(X_copy, pd.DataFrame):
            age_ser = X_copy.iloc[:, 0]
        else:
            age_ser = pd.Series(X_copy.flatten())
            
        age_numeric = pd.to_numeric(age_ser, errors='coerce')
        bins = [0, 18, 25, 35, np.inf]
        labels = ['Teens', 'Young Adult', 'Adult', 'Senior']
        
        # We must return a DataFrame or 2D array for ColumnTransformer compatibility
        age_groups = pd.cut(age_numeric, bins=bins, labels=labels)
        return pd.DataFrame({'age_group': age_groups})
