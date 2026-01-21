# Deployment Guide

## Overview

This guide covers deploying the Breast Cancer Prediction System to multiple cloud platforms.

---

## Option 1: Render.com (Recommended for Beginners)

Render is the easiest deployment option with automatic Git integration.

### Prerequisites
- GitHub account
- GitHub repository with this project
- Render.com account (free)

### Deployment Steps

#### Step 1: Push Code to GitHub
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR-USERNAME/BreastCancer_Project_UreighoOgheneyoleme_22CG031969.git
git push -u origin main
```

#### Step 2: Create Render Account
- Visit https://render.com
- Sign up with GitHub
- Click "Authorize render-oss"

#### Step 3: Create New Service
- Click "New +" → "Web Service"
- Search for your repository
- Click "Connect"

#### Step 4: Configure Service
- **Name**: breast-cancer-prediction
- **Environment**: Python 3
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `gunicorn app:app`
- **Plan**: Free

#### Step 5: Add Environment Variables
- Click "Environment"
- Add variable: `FLASK_ENV` = `production`

#### Step 6: Deploy
- Click "Create Web Service"
- Wait for deployment (2-3 minutes)
- Your app will be live at `https://breast-cancer-prediction.onrender.com`

### Render Dashboard
- Monitor logs: Render Dashboard → Logs
- Restart app: Render Dashboard → Restart
- View deployment: Open web URL

---

## Option 2: PythonAnywhere.com

PythonAnywhere is ideal for simple Python web apps.

### Prerequisites
- PythonAnywhere account (free tier available)
- Project files

### Deployment Steps

#### Step 1: Create Account
- Visit https://www.pythonanywhere.com
- Click "Start exploring PythonAnywhere"
- Create free account

#### Step 2: Upload Files
- Log in to PythonAnywhere
- Go to "Files"
- Create new folder: `/mysite/breast-cancer`
- Upload all project files

#### Step 3: Create Web App
- Click "Web" tab
- Click "Add a new web app"
- Choose "Flask"
- Python version: 3.8 or higher

#### Step 4: Configure WSGI File
- Go to "Web" → Your Web App
- Click WSGI configuration file
- Replace content with:

```python
import sys
path = '/home/YOUR-USERNAME/mysite/breast-cancer'
if path not in sys.path:
    sys.path.append(path)

from app import app as application
```

#### Step 5: Set Source Directory
- In Web App configuration
- Virtualenv: Create new virtualenv
- Source code: `/home/YOUR-USERNAME/mysite/breast-cancer`

#### Step 6: Install Dependencies
- Click "Web Console"
- Run commands:
```bash
cd /home/YOUR-USERNAME/mysite/breast-cancer
pip install -r requirements.txt
```

#### Step 7: Reload Web App
- Go to "Web" tab
- Click "Reload" button
- Your app will be live at `https://YOUR-USERNAME.pythonanywhere.com`

### PythonAnywhere Management
- View logs: Web app page → Logs
- Monitor usage: Account page
- Configure domain: Web tab

---

## Option 3: Streamlit Cloud

Streamlit Cloud is best for rapid deployment.

### Prerequisites
- Streamlit account
- GitHub repository
- GitHub authorization

### Conversion to Streamlit

First, convert the Flask app to Streamlit (`streamlit_app.py`):

```python
import streamlit as st
import pandas as pd
import joblib
import os

# Page config
st.set_page_config(
    page_title="Breast Cancer Prediction",
    page_icon="🔬",
    layout="wide"
)

# Disclaimer
st.warning("⚠️ DISCLAIMER: This system is for educational purposes only.")

# Load model
@st.cache_resource
def load_model():
    model = joblib.load('model/breast_cancer_model.pkl')
    scaler = joblib.load('model/scaler.pkl')
    return model, scaler

model, scaler = load_model()

# Title
st.title("🔬 Breast Cancer Prediction System")

# Input form
col1, col2 = st.columns(2)

with col1:
    mean_radius = st.number_input("Mean Radius", min_value=0.0, value=12.5)
    mean_texture = st.number_input("Mean Texture", min_value=0.0, value=18.3)
    mean_perimeter = st.number_input("Mean Perimeter", min_value=0.0, value=80.5)

with col2:
    mean_area = st.number_input("Mean Area", min_value=0.0, value=490.2)
    mean_smoothness = st.number_input("Mean Smoothness", min_value=0.0, max_value=1.0, value=0.095)

# Predict
if st.button("Predict"):
    # Prepare input
    input_data = pd.DataFrame([{
        'mean radius': mean_radius,
        'mean texture': mean_texture,
        'mean perimeter': mean_perimeter,
        'mean area': mean_area,
        'mean smoothness': mean_smoothness
    }])
    
    # Scale
    input_scaled = scaler.transform(input_data)
    
    # Predict
    prediction = model.predict(input_scaled)[0]
    probabilities = model.predict_proba(input_scaled)[0]
    
    # Display results
    diagnosis = "Benign" if prediction == 1 else "Malignant"
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Diagnosis", diagnosis)
    with col2:
        st.metric("Confidence", f"{max(probabilities)*100:.2f}%")
    with col3:
        st.metric("Accuracy", "~96%")
    
    # Show probabilities
    st.subheader("Probabilities")
    st.bar_chart({
        'Malignant': probabilities[0],
        'Benign': probabilities[1]
    })
```

### Deployment Steps

#### Step 1: Push to GitHub
```bash
git add streamlit_app.py
git commit -m "Add Streamlit version"
git push
```

#### Step 2: Deploy on Streamlit Cloud
- Visit https://streamlit.io/cloud
- Click "New app"
- Select your GitHub repository
- Select branch: `main`
- Set main file path: `streamlit_app.py`
- Click "Deploy"

#### Step 3: Access Your App
- App will be live at: `https://your-username-breast-cancer.streamlit.app`

---

## Option 4: Vercel (Advanced)

Vercel is suitable for serverless deployment.

### Prerequisites
- Vercel account
- GitHub repository
- Node.js installed locally

### Deployment Steps

#### Step 1: Install Vercel CLI
```bash
npm install -g vercel
```

#### Step 2: Login to Vercel
```bash
vercel login
```

#### Step 3: Deploy
```bash
vercel
```

Follow prompts:
- Link to existing project? No
- Project name: `breast-cancer-prediction`
- Directory: `.`
- Build command: `pip install -r requirements.txt`

#### Step 4: Access Your App
- App will be live at Vercel provided URL

---

## Option 5: Docker Deployment

For maximum portability.

### Create Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["gunicorn", "app:app", "--bind", "0.0.0.0:5000"]
```

### Create .dockerignore

```
venv/
.git
__pycache__
.pytest_cache
*.pyc
```

### Build and Run

```bash
# Build image
docker build -t breast-cancer-app .

# Run container
docker run -p 5000:5000 breast-cancer-app

# Access at http://localhost:5000
```

### Deploy Docker Image

```bash
# Tag image
docker tag breast-cancer-app YOUR-DOCKER-HUB-ID/breast-cancer-app:latest

# Push to Docker Hub
docker push YOUR-DOCKER-HUB-ID/breast-cancer-app:latest
```

---

## Environment Variables

### Development
```
FLASK_ENV=development
FLASK_DEBUG=True
```

### Production
```
FLASK_ENV=production
FLASK_DEBUG=False
SECRET_KEY=your-secret-key-here
```

### Platform-Specific

**Render.com**:
- Set in Dashboard → Service → Environment

**PythonAnywhere**:
- Set in Web app → WSGI configuration

**Streamlit Cloud**:
- Set in GitHub repository → Settings → Secrets

---

## Post-Deployment Checklist

- [ ] App loads without errors
- [ ] Home page displays correctly
- [ ] Form accepts input
- [ ] Predictions return results
- [ ] Results display correctly
- [ ] No sensitive data in logs
- [ ] SSL/HTTPS enabled
- [ ] Custom domain configured (optional)

---

## Troubleshooting

### App Not Loading

1. Check logs in platform dashboard
2. Verify dependencies in requirements.txt
3. Check model files are included
4. Verify Python version compatibility

### Predictions Not Working

1. Check model files are in `/model` directory
2. Verify model files are readable
3. Check feature names match
4. Review error logs

### Slow Performance

1. Upgrade to paid tier
2. Use faster algorithm (reduce model complexity)
3. Enable caching
4. Use CDN for static files

### Database Connection Issues

1. Check database credentials
2. Verify firewall rules
3. Test connection locally
4. Check environment variables

---

## Custom Domain

### Render.com
- Dashboard → Web App → Custom Domain
- Add DNS record to domain provider

### PythonAnywhere
- Account → Domains
- Add custom domain
- Update DNS records

### Streamlit Cloud
- App Settings → Custom domain
- Update DNS to Streamlit servers

---

## Monitoring

### View Logs
- Render: Dashboard → Logs
- PythonAnywhere: Web app → Logs
- Streamlit: App Settings → Logs

### Monitor Performance
- Check response times
- Monitor error rates
- Track resource usage
- Review access logs

### Setup Alerts (Optional)
- Render: Set up deployment hooks
- PythonAnywhere: Email notifications
- Custom: Use third-party monitoring

---

## Scaling

### For High Traffic

1. **Upgrade Plan**
   - Move from free to paid tier
   - Allocate more resources

2. **Load Balancing**
   - Deploy multiple instances
   - Use load balancer

3. **Caching**
   - Cache model predictions
   - Cache static files
   - Use CDN

4. **Database Optimization**
   - Index frequently queried data
   - Archive old data

---

## Security Best Practices

1. **Disable Debug Mode**
   ```python
   app.run(debug=False)
   ```

2. **Use HTTPS Only**
   ```python
   from flask_talisman import Talisman
   Talisman(app, force_https=True)
   ```

3. **Validate Input**
   - Already implemented in app.py

4. **Use Environment Variables**
   - Store secrets in env vars
   - Never commit secrets to Git

5. **Keep Dependencies Updated**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt --upgrade
   ```

---

## Cost Analysis

### Monthly Costs (Approximate)

| Platform | Free Tier | Paid (Starter) |
|----------|-----------|---|
| Render.com | ✓ (limited) | $7/month |
| PythonAnywhere | ✓ (limited) | $5/month |
| Streamlit | ✓ (unlimited) | N/A |
| Vercel | ✓ (generous) | $20/month |
| Heroku | ✗ (discontinued) | N/A |

### Recommendations

- **Best Free Option**: Streamlit Cloud
- **Best Paid Option**: Render.com
- **Best for Learning**: PythonAnywhere

---

## Maintenance

### Weekly
- Check deployment logs
- Monitor error rates
- Test predictions

### Monthly
- Update dependencies
- Review performance metrics
- Backup important data

### Quarterly
- Security audit
- Performance optimization
- Feature updates

---

## Support Resources

- Render: https://render.com/docs
- PythonAnywhere: https://www.pythonanywhere.com/help/
- Streamlit: https://docs.streamlit.io/
- Vercel: https://vercel.com/docs
- Flask: https://flask.palletsprojects.com/

---

## Common Issues and Solutions

### Model File Not Found
```python
# Solution: Copy model files to deployment
# Ensure model/ directory is included in upload
```

### Port Already In Use
```python
# Solution: Use environment variable
import os
port = int(os.environ.get('PORT', 5000))
app.run(port=port)
```

### Out of Memory
```python
# Solution: Reduce batch size
# Limit concurrent predictions
# Use lighter model format
```

---

**Happy Deploying! 🚀**
