# QUICK REFERENCE GUIDE

## 🚀 Start Application Quickly

### Windows
```batch
Double-click: run.bat
```

### macOS/Linux
```bash
bash run.sh
```

### Manual
```bash
python app.py
```

**URL**: http://localhost:5000

---

## 📋 Project at a Glance

| Aspect | Details |
|--------|---------|
| **Algorithm** | Support Vector Machine (SVM) with RBF Kernel |
| **Framework** | Flask 2.0+ |
| **Model Format** | Joblib (.pkl) |
| **Accuracy** | ~96-97% |
| **Deployment** | Ready for Render, PythonAnywhere, Streamlit, Vercel |
| **Status** | ✅ Complete |

---

## 📂 Key Files

| File | Purpose |
|------|---------|
| `app.py` | Flask web application |
| `model_building.ipynb` | Model development notebook |
| `templates/index.html` | Web interface |
| `static/style.css` | Styling |
| `static/script.js` | JavaScript logic |
| `requirements.txt` | Dependencies |
| `README.md` | Documentation |

---

## 🔧 Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Train model (auto on first run)
python app.py

# Or manual training
python model_training.py
```

---

## 📊 Input Features

1. **Mean Radius** (6-35 mm)
2. **Mean Texture** (10-40 intensity)
3. **Mean Perimeter** (40-190 mm)
4. **Mean Area** (150-2500 mm²)
5. **Mean Smoothness** (0.05-0.15 ratio)

---

## 📈 Output

- **Diagnosis**: Benign / Malignant
- **Confidence**: 0-100%
- **Probabilities**: For each class
- **Input Used**: Values submitted

---

## 🌐 API Endpoints

```
GET /                    → Web interface
POST /predict            → Make prediction
GET /api/info            → System info
GET /api/health          → Health check
```

### Example Request
```json
POST /predict
{
  "mean_radius": 12.5,
  "mean_texture": 18.3,
  "mean_perimeter": 80.5,
  "mean_area": 490.2,
  "mean_smoothness": 0.095
}
```

### Example Response
```json
{
  "success": true,
  "diagnosis": "Benign",
  "confidence": 95.23,
  "probability_malignant": 0.0477,
  "probability_benign": 0.9523,
  "input_values": {...}
}
```

---

## 🚀 Deploy

### Render.com (Easiest)
1. Push to GitHub
2. Connect Render
3. Auto-deploy

### PythonAnywhere
1. Upload files
2. Configure Flask app
3. Access via URL

### Streamlit Cloud
1. Push to GitHub
2. Connect Streamlit
3. Auto-deploy

---

## 🆘 Troubleshooting

| Issue | Solution |
|-------|----------|
| Python not found | Install Python 3.8+ |
| Module not found | `pip install -r requirements.txt` |
| Port in use | Change port in app.py |
| Model not found | Run `python model_training.py` |
| Prediction fails | Check input values format |

---

## 📞 Documentation

- 📘 **README.md** - Full overview
- 📗 **INSTALLATION.md** - Setup guide
- 📕 **DEPLOYMENT.md** - Deployment guide
- 📙 **SUMMARY.md** - Project summary

---

## ⚠️ DISCLAIMER

This system is for **EDUCATIONAL PURPOSES ONLY**.  
Not intended for medical diagnosis.  
Always consult healthcare professionals.

---

## ✅ Submission Info

**File**: `BreastCancer_hosted_webGUI_link.txt`

Contains:
- Name
- Matric Number
- Algorithm Used
- Model Persistence Method
- Live URL (after deployment)
- GitHub Link

---

## 📝 Key Information

- **Author**: Ureigho Ogheneyoleme
- **Matric**: 22CG031969
- **Algorithm**: SVM
- **Persistence**: Joblib
- **Dataset**: Wisconsin Breast Cancer
- **Features**: 5 selected
- **Accuracy**: ~96-97%
- **Status**: ✅ Ready

---

## 🎓 Learning Path

1. Review README.md
2. Install dependencies
3. Run application locally
4. Test predictions
5. Review Jupyter notebook
6. Deploy to platform

---

## 💡 Tips

- Use virtual environments
- Keep dependencies updated
- Test locally before deployment
- Check logs for errors
- Use production settings for deployment

---

## 🔗 Useful Links

- Flask: https://flask.palletsprojects.com/
- scikit-learn: https://scikit-learn.org/
- Render: https://render.com/
- PythonAnywhere: https://www.pythonanywhere.com/
- Streamlit: https://streamlit.io/

---

**Project Complete! Ready for Submission** ✅

Last Updated: January 22, 2026
