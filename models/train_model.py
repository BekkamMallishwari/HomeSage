import pandas as pd
import numpy as np
import pickle
from pathlib import Path
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "properties.csv"
MODELS_DIR = BASE_DIR / "models"
MODELS_DIR.mkdir(parents=True, exist_ok=True)

# ── Load data ──────────────────────────────────────────────────────────────
df = pd.read_csv(DATA_PATH)

# ── Encode categoricals ────────────────────────────────────────────────────
encoders = {}
cat_cols = ["sector", "property_type", "facing", "furnishing_status"]
for col in cat_cols:
    le = LabelEncoder()
    df[col + "_enc"] = le.fit_transform(df[col])
    encoders[col] = le

# ── Feature matrix ─────────────────────────────────────────────────────────
feature_cols = [
    "sector_enc", "property_type_enc", "bhk", "built_up_area",
    "facing_enc", "furnishing_status_enc",
    "age_of_property", "floor", "total_floors", "num_amenities"
]
X = df[feature_cols]
y = df["price"]

# ── Train / test split ─────────────────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ── Model ──────────────────────────────────────────────────────────────────
model = GradientBoostingRegressor(
    n_estimators=200, learning_rate=0.08, max_depth=5,
    subsample=0.85, random_state=42
)
model.fit(X_train, y_train)

# ── Evaluate ───────────────────────────────────────────────────────────────
preds = model.predict(X_test)
mae  = mean_absolute_error(y_test, preds)
r2   = r2_score(y_test, preds)
print(f"MAE : ₹{mae:,.0f}")
print(f"R²  : {r2:.4f}")

# ── Cosine-similarity matrix for recommendations ───────────────────────────
sim_matrix = cosine_similarity(X)

# ── Persist everything ─────────────────────────────────────────────────────
with open(MODELS_DIR / "model.pkl",      "wb") as f: pickle.dump(model,      f)
with open(MODELS_DIR / "encoders.pkl",   "wb") as f: pickle.dump(encoders,   f)
with open(MODELS_DIR / "sim_matrix.pkl", "wb") as f: pickle.dump(sim_matrix, f)
with open(MODELS_DIR / "feature_cols.pkl","wb") as f: pickle.dump(feature_cols, f)
df.to_pickle(MODELS_DIR / "df.pkl")

print("All model artifacts saved to models/")
