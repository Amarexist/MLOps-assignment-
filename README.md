# MLOps Assignment — Mac Setup Guide

## Prerequisites
Make sure you have Python 3.10+ installed on your Mac.

## One-time Setup

```bash
# 1. Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 2. Install dependencies
pip install dvc mlflow scikit-learn fastapi uvicorn pandas numpy joblib requests
```

## Assignment 1 — DVC

```bash
# Run from project root
python create_data.py
dvc add data/raw.csv
git add data/raw.csv.dvc data/.gitignore
git commit -m "add raw dataset"
dvc repro
dvc dag
dvc diff
```

## Assignment 2 — MLflow

```bash
# Run from project root
python train_models.py

# Launch MLflow UI
mlflow ui --backend-store-uri sqlite:///mlflow.db
# Open http://localhost:5000 in browser
```

## Assignment 3 — FastAPI

```bash
# Run from my-fraud-api/
cd my-fraud-api
python generate_model.py
uvicorn app:app --reload --port 8000

# In a new terminal tab:
python test_api.py

# Test health endpoint:
curl http://127.0.0.1:8000/health
```

## Swagger UI
Open http://localhost:8000/docs in your browser
