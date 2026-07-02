from pathlib import Path
import joblib


MODEL_PATH = Path("models/trained/isolation_forest.pkl")
SCALER_PATH = Path("models/trained/scaler.pkl")


def load_model_and_scaler():
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    return model, scaler