"""
Breast Cancer Prediction System - Web GUI
Author: Ureigho Ogheneyoleme (22CG031969)

DISCLAIMER: This system is for educational purposes only and must not be used 
as a medical diagnostic tool.

Flask-based web application for breast cancer prediction using a trained SVM model.
"""

from flask import Flask, render_template, request, jsonify
import joblib
import pandas as pd
import os
import traceback
from model_training import train_model

app = Flask(__name__)

# Model and scaler paths
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model', 'breast_cancer_model.pkl')
SCALER_PATH = os.path.join(os.path.dirname(__file__), 'model', 'scaler.pkl')
FEATURES_PATH = os.path.join(os.path.dirname(__file__), 'model', 'feature_names.pkl')

# Global variables to store loaded model and scaler
model = None
scaler = None
feature_names = None

def load_model():
    """Load the trained model, scaler, and feature names."""
    global model, scaler, feature_names
    
    try:
        if os.path.exists(MODEL_PATH):
            model = joblib.load(MODEL_PATH)
            print("✓ Model loaded successfully")
        else:
            print("✗ Model file not found at:", MODEL_PATH)
            return False
            
        if os.path.exists(SCALER_PATH):
            scaler = joblib.load(SCALER_PATH)
            print("✓ Scaler loaded successfully")
        else:
            print("✗ Scaler file not found at:", SCALER_PATH)
            return False
            
        if os.path.exists(FEATURES_PATH):
            feature_names = joblib.load(FEATURES_PATH)
            print("✓ Feature names loaded successfully")
        else:
            # Fallback to default feature names
            feature_names = [
                'mean radius',
                'mean texture',
                'mean perimeter',
                'mean area',
                'mean smoothness'
            ]
            print("✓ Using default feature names")
            
        return True
    except Exception as e:
        print(f"✗ Error loading model: {str(e)}")
        return False

@app.before_request
def before_request():
    """Load model before handling requests."""
    global model, scaler, feature_names
    if model is None or scaler is None:
        if not load_model():
            print("Warning: Model not loaded. Please ensure model files exist in the 'model' directory.")

@app.route('/')
def index():
    """Render the home page."""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """
    Handle prediction requests.
    Expected JSON format:
    {
        "mean_radius": float,
        "mean_texture": float,
        "mean_perimeter": float,
        "mean_area": float,
        "mean_smoothness": float
    }
    """
    try:
        # Get JSON data from request
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'error': 'No data provided'
            }), 400
        
        # Validate that model is loaded
        if model is None or scaler is None:
            return jsonify({
                'success': False,
                'error': 'Model not loaded. Please check model files.'
            }), 500
        
        # Extract features in the correct order
        features_dict = {
            'mean radius': float(data.get('mean_radius', 0)),
            'mean texture': float(data.get('mean_texture', 0)),
            'mean perimeter': float(data.get('mean_perimeter', 0)),
            'mean area': float(data.get('mean_area', 0)),
            'mean smoothness': float(data.get('mean_smoothness', 0))
        }
        
        # Validate input ranges (optional but recommended)
        if features_dict['mean radius'] <= 0:
            return jsonify({
                'success': False,
                'error': 'Mean Radius must be positive'
            }), 400
        
        if features_dict['mean_texture'] < 0:
            return jsonify({
                'success': False,
                'error': 'All feature values must be non-negative'
            }), 400
        
        # Create DataFrame with features in correct order
        input_df = pd.DataFrame([features_dict])
        
        # Scale the input features
        input_scaled = scaler.transform(input_df)
        
        # Make prediction
        prediction = model.predict(input_scaled)[0]
        probabilities = model.predict_proba(input_scaled)[0]
        
        # Determine diagnosis
        diagnosis = 'Benign' if prediction == 1 else 'Malignant'
        confidence = float(max(probabilities) * 100)
        
        # Prepare response
        response = {
            'success': True,
            'diagnosis': diagnosis,
            'confidence': round(confidence, 2),
            'probability_malignant': round(float(probabilities[0]), 4),
            'probability_benign': round(float(probabilities[1]), 4),
            'input_values': features_dict
        }
        
        return jsonify(response), 200
        
    except ValueError as ve:
        print(f"ValueError: {str(ve)}\n{traceback.format_exc()}")
        return jsonify({
            'success': False,
            'error': f'Invalid input: {str(ve)}'
        }), 400
        
    except Exception as e:
        print(f"Error: {str(e)}\n{traceback.format_exc()}")
        return jsonify({
            'success': False,
            'error': f'An error occurred: {str(e)}'
        }), 500

@app.route('/api/info', methods=['GET'])
def info():
    """Return API information."""
    return jsonify({
        'name': 'Breast Cancer Prediction System',
        'version': '1.0',
        'author': 'Ureigho Ogheneyoleme (22CG031969)',
        'algorithm': 'Support Vector Machine (SVM)',
        'features': feature_names,
        'disclaimer': 'Educational purposes only. Not for medical diagnosis.'
    }), 200

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint."""
    model_status = 'loaded' if model is not None else 'not_loaded'
    return jsonify({
        'status': 'healthy',
        'model': model_status
    }), 200

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500

if __name__ == '__main__':
    print("\n" + "="*60)
    print("Breast Cancer Prediction System - Flask Application")
    print("="*60)
    print(f"Model Path: {MODEL_PATH}")
    print(f"Scaler Path: {SCALER_PATH}")
    print("="*60 + "\n")
    
    # Try to train model if not available
    print("Checking for model files...")
    if not os.path.exists(MODEL_PATH):
        print("⚙️  Model files not found. Training model...")
        if train_model():
            print("✓ Model training completed.\n")
        else:
            print("⚠ Warning: Model training failed.\n")
    
    # Try to load model on startup
    if load_model():
        print("\n✓ All models loaded successfully!")
        print(f"Features: {feature_names}\n")
    else:
        print("\n⚠ Warning: Could not load model files. Please run model_building.ipynb first.\n")
    
    # Start Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)
