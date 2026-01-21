"""
Breast Cancer Model Training Script
Generates model files if they don't exist
"""

import os
import pandas as pd
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
import joblib

def train_model():
    """Train and save the model"""
    
    # Check if model already exists
    model_path = './model/breast_cancer_model.pkl'
    if os.path.exists(model_path):
        print("✓ Model already exists. Skipping training.")
        return True
    
    print("Training model...")
    
    try:
        # Create model directory if it doesn't exist
        os.makedirs('./model', exist_ok=True)
        
        # Load dataset
        cancer_data = load_breast_cancer()
        X = pd.DataFrame(cancer_data.data, columns=cancer_data.feature_names)
        y = pd.Series(cancer_data.target, name='diagnosis')
        
        # Select features
        selected_features = [
            'mean radius',
            'mean texture',
            'mean perimeter',
            'mean area',
            'mean smoothness'
        ]
        
        X_selected = X[selected_features].copy()
        
        # Feature scaling
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X_selected)
        X_scaled = pd.DataFrame(X_scaled, columns=selected_features)
        
        # Train-test split
        X_train, X_test, y_train, y_test = train_test_split(
            X_scaled, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Train SVM model
        model = SVC(kernel='rbf', C=1.0, gamma='scale', random_state=42, probability=True)
        model.fit(X_train, y_train)
        
        # Save model
        joblib.dump(model, model_path)
        joblib.dump(scaler, './model/scaler.pkl')
        joblib.dump(selected_features, './model/feature_names.pkl')
        
        print(f"✓ Model saved to {model_path}")
        print(f"✓ Scaler saved to ./model/scaler.pkl")
        print(f"✓ Features saved to ./model/feature_names.pkl")
        
        return True
        
    except Exception as e:
        print(f"✗ Error training model: {str(e)}")
        return False

if __name__ == '__main__':
    train_model()
