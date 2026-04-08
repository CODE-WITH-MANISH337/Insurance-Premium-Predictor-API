# 🚀 Insurance Premium Predictor API

[![FastAPI](https://img.shields.io/badge/FastAPI-Modern%20Web%20Framework-black?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://python.org)
[![Docker](https://img.shields.io/badge/Docker-Containerized-blue?logo=docker)](https://docker.com)

A **FastAPI-powered REST API** for predicting **insurance premium categories** (Low, Medium, High) using a machine learning model. Input user health, lifestyle, financial, and demographic data to get instant predictions with confidence scores.

## ✨ Features
- **🧠 ML-Powered Predictions**: Pre-trained sklearn model (v1.0.0) for premium categorization.
- **📊 Rich Outputs**: Category, confidence score, and full probability distribution.
- **🔒 Input Validation**: Pydantic models with computed fields (BMI, risk level, age group, city tier).
- **⚡ Auto-Docs**: Interactive Swagger UI & ReDoc at `/docs` and `/redoc`.
- **🐳 Docker-Ready**: One-command deployment.
- **🏥 Health Checks**: `/health` endpoint for monitoring model status.

## 🚀 Quick Start

### 🐍 Local Development
```bash
# Clone & Install
pip install -r requirement.txt  # Note: Rename to requirements.txt for standard

# Run Server
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```
Open http://localhost:8000/docs for interactive API docs.

### 🐳 Docker
```bash
docker build -t insurance-predictor .
docker run -p 8000:8000 insurance-predictor
```

## 📖 API Endpoints

| Endpoint | Method | Description | Response |
|---------|--------|-------------|----------|
| `/` | GET | Welcome message | `{"message": "insurance preiumn predict"}` |
| `/health` | GET | Service & model status | `{"status": "OK", "version": "1.0.0", "model_loaded": true}` |
| `/predict` | POST | Predict premium category | [PredictionResponse](#predictionresponse) |

### 🔮 Example Prediction Request
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "age": 35,
    "weight": 75.5,
    "height": 1.75,
    "income_lpa": 12,
    "smoker": true,
    "city": "Mumbai",
    "occupation": "private_job"
  }'
```

**Computed Features (auto-generated):**
- `bmi`: 24.65
- `lifestyle_risk`: "medium" (smoker)
- `age_group`: "adult"
- `city_tier`: 1 (Tier-1 city)

**Sample Response:**
```json
{
  "prediction_category": "High",
  "confidence": 0.8432,
  "class_probabilities": {
    "Low": 0.01,
    "Medium": 0.15,
    "High": 0.84
  }
}
```

## 📋 Schemas

### UserInput
| Field | Type | Description |
|-------|------|-------------|
| `age` | int (1-119) | Age |
| `weight` | float (0-120 kg) | Weight in kg |
| `height` | float (0-2.5 m) | Height in meters |
| `income_lpa` | int (>0) | Annual income in LPA |
| `smoker` | bool | Smoker status |
| `city` | str | City (auto-tiered: Mumbai=1) |
| `occupation` | str | Enum: retired, freelancer, etc. |

### PredictionResponse
| Field | Type | Description |
|-------|------|-------------|
| `prediction_category` | str | "Low", "Medium", or "High" |
| `confidence` | float (0-1) | Max probability |
| `class_probabilities` | dict[str, float] | Full probs |

## 🛠 Tech Stack
- **Framework**: FastAPI, Uvicorn
- **ML**: scikit-learn, pandas, pickle
- **Validation**: Pydantic v2
- **Config**: Custom city tiers (Tier 1/2/3)

## 🤖 Model Details
- **Type**: Sklearn Classifier
- **Version**: 1.0.0
- **Inputs**: bmi, age_group, lifestyle_risk, city_tier, income_lpa, occupation
- **Outputs**: Multi-class probabilities

## 📁 Project Structure
```
.
├── app.py                 # FastAPI app & endpoints
├── Dockerfile             # Docker config
├── requirement.txt        # Dependencies (pip install -r)
├── config/
│   └── city_tier.py       # Tier 1/2 cities
├── model/
│   └── model.pkl          # Trained ML model
├── predict/
│   └── model_logic.py     # Load & predict
└── schema/
    ├── user_input.py      # Pydantic input
    └── prediction_reponses.py # Pydantic output
```

## 🤝 Contributing
1. Fork & PR
2. Fix typo: `mv requirement.txt requirements.txt`
3. Add tests, update model, etc.

## 📄 License
MIT - Feel free to use!

**Built with ❤️ using FastAPI**
