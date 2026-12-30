import joblib
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]

MODEL_PATH = (
    PROJECT_ROOT
    / "artifacts"
    / "models"
    / "hgb_selected_10.joblib"
)

artifact = joblib.load(MODEL_PATH)

model = artifact["model"]
features = artifact["features"]