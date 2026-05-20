import pickle
from pathlib import Path
import pandas as pd
import numpy as np

BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"
_cache = {}

def _resolve(path):
    path = Path(path)
    if not path.is_absolute():
        path = MODELS_DIR / path
    return path


def _load(path):
    path = _resolve(path)
    if path not in _cache:
        if not path.exists():
            raise FileNotFoundError(
                f"Model artifact not found: {path}. Run 'python models/train_model.py' first."
            )
        with open(path, "rb") as f:
            _cache[path] = pickle.load(f)
    return _cache[path]

def get_model():       return _load("model.pkl")
def get_encoders():    return _load("encoders.pkl")
def get_sim_matrix():  return _load("sim_matrix.pkl")
def get_feature_cols():return _load("feature_cols.pkl")
def get_df():          return _load("df.pkl")

def predict_price(sector, property_type, bhk, area,
                  facing, furnishing, age, floor, total_floors, num_amenities):
    model    = get_model()
    encoders = get_encoders()
    feat_cols= get_feature_cols()

    row = {
        "sector_enc":            encoders["sector"].transform([sector])[0],
        "property_type_enc":     encoders["property_type"].transform([property_type])[0],
        "bhk":                   bhk,
        "built_up_area":         area,
        "facing_enc":            encoders["facing"].transform([facing])[0],
        "furnishing_status_enc": encoders["furnishing_status"].transform([furnishing])[0],
        "age_of_property":       age,
        "floor":                 floor,
        "total_floors":          total_floors,
        "num_amenities":         num_amenities,
    }
    X = pd.DataFrame([row])[feat_cols]
    pred = model.predict(X)[0]
    low  = pred * 0.92
    high = pred * 1.08
    return pred, low, high

def get_recommendations(property_id, top_n=5):
    df         = get_df()
    sim_matrix = get_sim_matrix()
    idx = df[df["property_id"] == property_id].index
    if len(idx) == 0:
        return pd.DataFrame()
    i        = idx[0]
    scores   = list(enumerate(sim_matrix[i]))
    scores   = sorted(scores, key=lambda x: x[1], reverse=True)
    top_idx  = [s[0] for s in scores[1: top_n + 1]]
    return df.iloc[top_idx].copy()

def format_inr(value):
    if value >= 1e7:
        return f"₹{value/1e7:.2f} Cr"
    elif value >= 1e5:
        return f"₹{value/1e5:.2f} L"
    else:
        return f"₹{value:,.0f}"
