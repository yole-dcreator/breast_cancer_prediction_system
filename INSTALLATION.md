# Installation and Setup Guide

## Quick Setup (5 minutes)

### Step 1: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Start the Application
```bash
python app.py
```

The application will:
1. Check for model files
2. Train the model if needed (first run only)
3. Load the model and scaler
4. Start the Flask server on http://localhost:5000

### Step 3: Open in Browser
Navigate to: `http://localhost:5000`

---

## Detailed Installation Guide

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- 2GB RAM minimum
- 500MB disk space

### Windows Installation

#### 1. Install Python
- Download from https://www.python.org/downloads/
- Check "Add Python to PATH" during installation
- Verify installation: `python --version`

#### 2. Clone or Download Project
```bash
# Option 1: Download ZIP and extract
# Download from GitHub and extract to a folder

# Option 2: Clone with Git (if installed)
git clone https://github.com/your-username/BreastCancer_Project_UreighoOgheneyoleme_22CG031969
```

#### 3. Create Virtual Environment (Recommended)
```bash
# Navigate to project directory
cd BreastCancer_Project_UreighoOgheneyoleme_22CG031969

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# On PowerShell:
# venv\Scripts\Activate.ps1
```

#### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 5. Run Application
```bash
python app.py
```

#### 6. Access Application
- Open browser: http://localhost:5000
- Test the prediction system

---

### macOS Installation

#### 1. Install Python
```bash
# Using Homebrew
brew install python3

# Verify installation
python3 --version
```

#### 2. Clone Project
```bash
git clone https://github.com/your-username/BreastCancer_Project_UreighoOgheneyoleme_22CG031969
cd BreastCancer_Project_UreighoOgheneyoleme_22CG031969
```

#### 3. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 5. Run Application
```bash
python app.py
```

---

### Linux Installation

#### 1. Install Python
```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install python3 python3-pip python3-venv

# Fedora
sudo dnf install python3 python3-pip
```

#### 2. Clone Project
```bash
git clone https://github.com/your-username/BreastCancer_Project_UreighoOgheneyoleme_22CG031969
cd BreastCancer_Project_UreighoOgheneyoleme_22CG031969
```

#### 3. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 5. Run Application
```bash
python app.py
```

---

## Model Training

### Option 1: Automatic (Recommended)
The app automatically trains the model on first run if model files don't exist.

### Option 2: Manual Training via Jupyter
```bash
jupyter notebook model_building.ipynb
```
Run all cells to train and save the model.

### Option 3: Python Script
```bash
python model_training.py
```

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'sklearn'"

**Solution 1**: Install requirements
```bash
pip install -r requirements.txt
```

**Solution 2**: Install specific package
```bash
pip install scikit-learn
```

### Issue: "Port 5000 already in use"

**Windows**:
```bash
# Find process using port 5000
netstat -ano | findstr :5000

# Kill process
taskkill /PID <PID> /F

# Or change port in app.py
# Change: app.run(port=5000)
# To:     app.run(port=5001)
```

**macOS/Linux**:
```bash
# Find process
lsof -i :5000

# Kill process
kill -9 <PID>

# Or change port in app.py
```

### Issue: "Model file not found"

**Solution 1**: Run app again (auto-training)
```bash
python app.py
```

**Solution 2**: Run Jupyter notebook
```bash
jupyter notebook model_building.ipynb
```

**Solution 3**: Run training script
```bash
python model_training.py
```

### Issue: Out of Memory

**Solution**: Reduce dataset size in model_training.py
```python
# Before training
X_train = X_train.head(300)  # Limit samples
```

### Issue: Slow predictions

**Solution 1**: Use production WSGI server
```bash
gunicorn app:app
```

**Solution 2**: Enable caching
```python
# In app.py
@app.route('/predict')
@cache.cached(timeout=300)
def predict():
    ...
```

---

## Verification Checklist

After installation, verify everything works:

- [ ] Python installed: `python --version` (3.8+)
- [ ] Dependencies installed: `pip list` (should show Flask, scikit-learn, etc.)
- [ ] Model training successful: `model/breast_cancer_model.pkl` exists
- [ ] App starts: `python app.py` (no errors)
- [ ] Web interface loads: http://localhost:5000
- [ ] Prediction works: Enter values and get results
- [ ] Results display correctly: Diagnosis and probabilities shown

---

## Virtual Environment Tips

### Create Virtual Environment
```bash
python -m venv venv
```

### Activate Virtual Environment

**Windows**:
```bash
venv\Scripts\activate
```

**macOS/Linux**:
```bash
source venv/bin/activate
```

### Deactivate Virtual Environment
```bash
deactivate
```

### Benefits of Virtual Environment
- Isolated Python environment
- Project-specific dependencies
- Prevents version conflicts
- Easy cleanup (just delete folder)

---

## Updating Dependencies

### Check for Updates
```bash
pip list --outdated
```

### Update All Packages
```bash
pip install --upgrade pip
pip install -r requirements.txt --upgrade
```

### Update Specific Package
```bash
pip install --upgrade scikit-learn
```

---

## Development Setup

### For Contributing

#### 1. Fork Repository
Go to GitHub and fork the repository

#### 2. Clone Fork
```bash
git clone https://github.com/YOUR-USERNAME/BreastCancer_Project_UreighoOgheneyoleme_22CG031969
```

#### 3. Create Branch
```bash
git checkout -b feature/your-feature
```

#### 4. Install Dev Dependencies
```bash
pip install -r requirements.txt
pip install jupyter notebook pytest black flake8
```

#### 5. Make Changes

#### 6. Test Changes
```bash
# Run tests
pytest

# Format code
black app.py

# Check style
flake8 app.py
```

#### 7. Commit and Push
```bash
git add .
git commit -m "Description of changes"
git push origin feature/your-feature
```

#### 8. Create Pull Request
Go to GitHub and create a pull request

---

## Performance Optimization

### For Faster Predictions

1. **Use Production Server**:
   ```bash
   gunicorn app:app --workers 4
   ```

2. **Enable Response Caching**:
   ```python
   from flask_caching import Cache
   cache = Cache(app, config={'CACHE_TYPE': 'simple'})
   ```

3. **Load Model Once** (already done in app.py)

4. **Use Threading**:
   ```bash
   gunicorn app:app --threads 4
   ```

---

## Security Notes

1. Change debug mode for production:
   ```python
   app.run(debug=False)  # Not debug=True
   ```

2. Use HTTPS in production:
   ```python
   # Add SSL certificate
   app.run(ssl_context='adhoc')
   ```

3. Add environment variables:
   ```bash
   # Create .env file
   FLASK_ENV=production
   SECRET_KEY=your-secret-key
   ```

4. Enable CORS restrictions:
   ```python
   CORS(app, resources={r"/api/*": {"origins": "yourdomain.com"}})
   ```

---

## Getting Help

1. Check README.md
2. Review code comments
3. Check error messages
4. Consult Flask docs: https://flask.palletsprojects.com/
5. Consult scikit-learn docs: https://scikit-learn.org/

---

## Next Steps

1. ✓ Install and run application
2. ✓ Test predictions with sample data
3. ✓ Review model performance in notebook
4. ✓ Deploy to cloud platform
5. ✓ Share link with others

Good luck! 🚀
