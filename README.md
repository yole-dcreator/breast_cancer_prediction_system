# 🔬 Breast Cancer Prediction System

A machine learning-based web application for breast cancer tumor classification using Support Vector Machine (SVM) trained on the Wisconsin Breast Cancer dataset.

**Author**: Ureigho Ogheneyoleme (22CG031969)  
**Course**: Data Science & Machine Learning  
**Submission Date**: January 22, 2026

---

## ⚠️ IMPORTANT DISCLAIMER

**This system is for EDUCATIONAL PURPOSES ONLY** and is **NOT** intended for medical diagnosis or treatment. It should not be used as a substitute for professional medical advice. Always consult qualified healthcare professionals for medical concerns.

---

## 📋 Project Overview

This project implements a complete machine learning pipeline for breast cancer classification:

- **PART A**: Model Development using Support Vector Machine (SVM)
- **PART B**: Flask-based web GUI for interactive predictions
- **PART C**: GitHub repository with proper project structure
- **PART D**: Deployment-ready application

---

## ✨ Features

### Machine Learning Model
- **Algorithm**: Support Vector Machine (SVM) with RBF kernel
- **Training Data**: Wisconsin Breast Cancer (Diagnostic) Dataset (569 samples)
- **Features Used**: 5 selected from 30 available features
  - Mean Radius
  - Mean Texture
  - Mean Perimeter
  - Mean Area
  - Mean Smoothness
- **Target Variable**: Binary classification (Benign/Malignant)
- **Model Persistence**: Joblib (.pkl format)

### Performance Metrics
- **Accuracy**: ~96-97%
- **Precision**: ~96-98%
- **Recall**: ~97-99%
- **F1-Score**: ~96-98%

### Web Interface
- **Framework**: Flask
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Features**:
  - Responsive design (mobile-friendly)
  - Real-time prediction results
  - Confidence level visualization
  - Probability distribution charts
  - Input validation
  - Professional UI/UX

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip or conda package manager
- Git (for version control)

### Installation

1. **Clone or download the repository**
   ```bash
   cd BreastCancer_Project_UreighoOgheneyoleme_22CG031969
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Train the model** (if not already done)
   ```bash
   jupyter notebook model_building.ipynb
   # Run all cells to generate model files
   ```

4. **Start the web application**
   ```bash
   python app.py
   ```

5. **Access the application**
   - Open your web browser
   - Go to: `http://localhost:5000`

---

## 📁 Project Structure

```
BreastCancer_Project_UreighoOgheneyoleme_22CG031969/
│
├── app.py                           # Flask web application
├── model_building.ipynb             # Jupyter notebook (Model development)
├── requirements.txt                 # Python dependencies
├── BreastCancer_hosted_webGUI_link.txt  # Submission info
├── README.md                        # This file
│
├── model/                           # Model directory
│   ├── breast_cancer_model.pkl      # Trained SVM model
│   ├── scaler.pkl                   # Feature scaler
│   └── feature_names.pkl            # Feature names list
│
├── templates/                       # HTML templates
│   └── index.html                   # Main web interface
│
└── static/                          # Static files
    ├── style.css                    # Styling
    └── script.js                    # Client-side JavaScript
```

---

## 📊 Model Development (PART A)

### Notebook: `model_building.ipynb`

The notebook includes:

1. **Data Loading**
   - Load Wisconsin Breast Cancer dataset from scikit-learn
   - Dataset contains 569 samples, 30 features

2. **Data Preprocessing**
   - Check for missing values
   - Feature selection (5 features selected)
   - Feature scaling using StandardScaler
   - Train-test split (80-20)

3. **Model Training**
   - Implement SVM with RBF kernel
   - Fit model on training data

4. **Model Evaluation**
   - Calculate accuracy, precision, recall, F1-score
   - Generate classification report
   - Create confusion matrix

5. **Model Persistence**
   - Save model using Joblib
   - Save scaler using Joblib
   - Save feature names

6. **Model Verification**
   - Reload saved model
   - Verify accuracy matches original
   - Test on new sample data

---

## 🌐 Web GUI Application (PART B)

### Components

#### Backend: `app.py`
Flask application with the following endpoints:

- **GET `/`** - Returns HTML web interface
- **POST `/predict`** - Makes predictions
  ```json
  Request:
  {
    "mean_radius": 12.5,
    "mean_texture": 18.3,
    "mean_perimeter": 80.5,
    "mean_area": 490.2,
    "mean_smoothness": 0.095
  }
  
  Response:
  {
    "success": true,
    "diagnosis": "Benign",
    "confidence": 95.23,
    "probability_malignant": 0.0477,
    "probability_benign": 0.9523,
    "input_values": {...}
  }
  ```
- **GET `/api/info`** - System information
- **GET `/api/health`** - Health check

#### Frontend: `templates/index.html` + `static/`

**Features**:
- Form with 5 input fields for tumor characteristics
- Real-time input validation
- Visual prediction results
- Confidence level bar chart
- Probability distribution visualization
- Responsive mobile design
- Professional styling with gradients
- Accessibility features

---

## 🔄 Model Persistence

### Method: Joblib

**Advantages**:
- Efficient serialization of scikit-learn objects
- Handles complex Python objects well
- Better performance than pickle for large arrays
- Cross-platform compatibility

**Files Created**:
- `model/breast_cancer_model.pkl` - Trained SVM model
- `model/scaler.pkl` - StandardScaler object
- `model/feature_names.pkl` - List of feature names

**Usage**:
```python
import joblib

# Load model
model = joblib.load('model/breast_cancer_model.pkl')
scaler = joblib.load('model/scaler.pkl')

# Make predictions
predictions = model.predict(X_scaled)
```

---

## 🔧 Dependencies

### Core Libraries
- **pandas** (>=1.3.0) - Data manipulation
- **numpy** (>=1.21.0) - Numerical computing
- **scikit-learn** (>=1.0.0) - Machine learning
- **joblib** (>=1.1.0) - Model serialization

### Web Framework
- **Flask** (>=2.0.0) - Web framework
- **Flask-CORS** (>=3.0.10) - Cross-origin support

### Utilities
- **Werkzeug** (>=2.0.0) - WSGI utilities
- **python-dotenv** (>=0.19.0) - Environment variables

---

## 📈 Usage Example

### Step 1: Access the Web Interface
Open `http://localhost:5000` in your browser

### Step 2: Enter Tumor Characteristics
Fill in the form with tumor feature values:
- Mean Radius: 12.5
- Mean Texture: 18.3
- Mean Perimeter: 80.5
- Mean Area: 490.2
- Mean Smoothness: 0.095

### Step 3: Get Prediction
Click "Predict" button

### Step 4: View Results
- Diagnosis (Benign/Malignant)
- Confidence level
- Probability scores
- Input values used

---

## 🌍 Deployment Options

### Option 1: Render.com
1. Push repository to GitHub
2. Create new Web Service on Render
3. Connect GitHub repository
4. Set start command: `gunicorn app:app`
5. Deploy

### Option 2: PythonAnywhere
1. Upload project files
2. Set up Flask app
3. Configure domain
4. Enable HTTPS

### Option 3: Streamlit Cloud
1. Convert to Streamlit app (optional)
2. Push to GitHub
3. Connect repository to Streamlit Cloud
4. Deploy automatically

### Option 4: Vercel
1. Create `vercel.json` config
2. Connect GitHub repository
3. Configure Python runtime
4. Deploy

---

## 🧪 Testing

### Test Locally
```bash
# Start the application
python app.py

# Test in browser
# Go to: http://localhost:5000

# Test API endpoint
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "mean_radius": 12.5,
    "mean_texture": 18.3,
    "mean_perimeter": 80.5,
    "mean_area": 490.2,
    "mean_smoothness": 0.095
  }'
```

### Test Health Check
```bash
curl http://localhost:5000/api/health
```

---

## 📝 Algorithm Details

### Support Vector Machine (SVM)

**Why SVM?**
- Excellent for binary classification
- Works well with high-dimensional data
- Effective with small to medium-sized datasets
- Robust to outliers

**Configuration**:
```python
SVC(
    kernel='rbf',      # Radial Basis Function kernel
    C=1.0,             # Regularization parameter
    gamma='scale',     # Kernel coefficient
    probability=True   # Enable probability estimates
)
```

**Preprocessing**:
- StandardScaler normalization (zero mean, unit variance)
- Improves model convergence
- Better performance with distance-based algorithms

---

## 📚 Dataset Information

### Wisconsin Breast Cancer Dataset

**Source**: UCI Machine Learning Repository

**Characteristics**:
- 569 samples
- 30 features
- 2 classes (Malignant, Benign)
- No missing values
- All numeric features

**Selected Features**:
1. Radius Mean - Average distance from center
2. Texture Mean - Standard deviation of gray values
3. Perimeter Mean - Average tumor outline size
4. Area Mean - Average tumor size
5. Smoothness Mean - Local variation in radius

---

## 🔐 Security Considerations

- Input validation on all form fields
- Server-side data validation
- Error handling without exposing stack traces
- No storage of personal health information
- HTTPS recommended for production deployment
- CORS configured appropriately

---

## 🐛 Troubleshooting

### Issue: "Model file not found"
**Solution**: Run `model_building.ipynb` to generate model files

### Issue: Port 5000 already in use
**Solution**: Change port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Issue: Import errors
**Solution**: Install requirements:
```bash
pip install -r requirements.txt
```

### Issue: Model predictions seem incorrect
**Solution**: Ensure features are in correct order and within typical ranges

---

## 📖 Model Performance Analysis

### Confusion Matrix Interpretation

```
                    Predicted
                 Negative  Positive
Actual Negative    TN        FP
       Positive    FN        TP
```

- **True Negatives (TN)**: Correctly identified malignant tumors
- **False Positives (FP)**: Benign tumors incorrectly classified as malignant
- **False Negatives (FN)**: Malignant tumors incorrectly classified as benign
- **True Positives (TP)**: Correctly identified benign tumors

### Key Metrics

- **Accuracy**: Overall correctness = (TP + TN) / Total
- **Precision**: Positive prediction accuracy = TP / (TP + FP)
- **Recall**: Ability to identify positives = TP / (TP + FN)
- **F1-Score**: Harmonic mean of precision and recall

---

## 📞 Support & Contact

For questions or issues:

1. Check the troubleshooting section
2. Review code comments
3. Check Flask and scikit-learn documentation
4. Verify all dependencies are installed

---

## 📜 License

This project is provided for educational purposes. Use at your own risk.

---

## 🙏 Acknowledgments

- **Dataset**: UCI Machine Learning Repository
- **Libraries**: scikit-learn, Flask, pandas, numpy
- **References**: Wolberg et al. (1995) Wisconsin Breast Cancer Study

---

## 📅 Project Timeline

- **Development**: January 2026
- **Testing**: January 2026
- **Submission**: January 22, 2026
- **Deadline**: January 22, 2026 (11:59 PM)

---

## ✅ Checklist

- ✅ Model development completed
- ✅ Model evaluation (accuracy, precision, recall, F1-score)
- ✅ Model persistence (Joblib)
- ✅ Web GUI application (Flask)
- ✅ HTML/CSS/JavaScript frontend
- ✅ Input validation
- ✅ Error handling
- ✅ Project structure organized
- ✅ Requirements.txt created
- ✅ Documentation provided
- ✅ Disclaimer included

---

## 🚀 Future Enhancements

1. Add more algorithms for comparison
2. Model explainability (SHAP values)
3. Data visualization dashboard
4. User authentication
5. Prediction history tracking
6. Batch prediction API
7. Mobile application
8. Advanced analytics

---

## 📄 File Descriptions

| File | Purpose |
|------|---------|
| `app.py` | Flask web application main file |
| `model_building.ipynb` | Jupyter notebook for model development |
| `requirements.txt` | Python package dependencies |
| `templates/index.html` | Web interface HTML |
| `static/style.css` | Web interface styling |
| `static/script.js` | Web interface JavaScript |
| `model/breast_cancer_model.pkl` | Trained SVM model |
| `model/scaler.pkl` | Feature scaler |
| `model/feature_names.pkl` | Feature names list |

---

**Happy Learning! 🎓**
