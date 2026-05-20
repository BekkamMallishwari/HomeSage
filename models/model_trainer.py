import pandas as pd
import numpy as np
import pickle
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, r2_score
from utils.helper import load_data, preprocess_data, encode_features

MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "models", "homesage_model.pkl")


def train_model():
    """Train the price prediction model and save to disk."""
    print("Loading data...")
    df = load_data()
    df = preprocess_data(df)

    df_enc, le_type, le_sector = encode_features(df)

    feature_cols = [
        'property_type_enc', 'sector_enc', 'bhk', 'area_sqft',
        'floor', 'total_floors', 'age_years', 'parking',
        'gym', 'pool', 'garden', 'security', 'lift', 'amenity_count'
    ]

    X = df_enc[feature_cols].fillna(0)
    y = df_enc['price_lakhs']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('model', GradientBoostingRegressor(
            n_estimators=200,
            learning_rate=0.1,
            max_depth=5,
            random_state=42
        ))
    ])

    print("Training model...")
    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print(f"Model Performance:")
    print(f"  MAE: ₹{mae:.2f} Lakhs")
    print(f"  R² Score: {r2:.4f}")

    model_data = {
        'pipeline': pipeline,
        'le_type': le_type,
        'le_sector': le_sector,
        'feature_cols': feature_cols,
        'mae': mae,
        'r2': r2
    }

    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    with open(MODEL_PATH, 'wb') as f:
        pickle.dump(model_data, f)

    print(f"Model saved to {MODEL_PATH}")
    return model_data


def load_model():
    """Load the trained model from disk. Train if not exists."""
    if not os.path.exists(MODEL_PATH):
        print("No saved model found. Training now...")
        return train_model()

    with open(MODEL_PATH, 'rb') as f:
        model_data = pickle.load(f)
    return model_data


def predict_price(model_data, property_type, sector, bhk, area_sqft,
                  floor, total_floors, age_years, parking,
                  gym, pool, garden, security, lift):
    """Predict price for given property features."""
    pipeline = model_data['pipeline']
    le_type = model_data['le_type']
    le_sector = model_data['le_sector']

    # Handle unseen labels safely
    if property_type in le_type.classes_:
        type_enc = le_type.transform([property_type])[0]
    else:
        type_enc = 0

    if sector in le_sector.classes_:
        sector_enc = le_sector.transform([sector])[0]
    else:
        sector_enc = 0

    amenity_count = sum([parking, gym, pool, garden, security, lift])

    features = np.array([[
        type_enc, sector_enc, bhk, area_sqft,
        floor, total_floors, age_years, parking,
        gym, pool, garden, security, lift, amenity_count
    ]])

    predicted = pipeline.predict(features)[0]
    lower = predicted * 0.90
    upper = predicted * 1.10

    return predicted, lower, upper


if __name__ == "__main__":
    train_model()
