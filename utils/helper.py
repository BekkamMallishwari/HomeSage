import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
import os

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "properties.csv")

def load_data():
    """Load and return the properties dataset."""
    df = pd.read_csv(DATA_PATH)
    return df

def preprocess_data(df):
    """Preprocess the dataset for ML and analytics."""
    df = df.copy()
    df['price_per_sqft'] = (df['price_lakhs'] * 100000) / df['area_sqft']
    df['amenity_count'] = df[['gym', 'pool', 'garden', 'security', 'lift', 'parking']].sum(axis=1)
    df['price_category'] = pd.cut(
        df['price_lakhs'],
        bins=[0, 50, 100, 200, float('inf')],
        labels=['Budget', 'Mid-Range', 'Premium', 'Luxury']
    )
    return df

def encode_features(df):
    """Encode categorical features for ML."""
    df_encoded = df.copy()
    le_type = LabelEncoder()
    le_sector = LabelEncoder()
    df_encoded['property_type_enc'] = le_type.fit_transform(df_encoded['property_type'])
    df_encoded['sector_enc'] = le_sector.fit_transform(df_encoded['sector'])
    return df_encoded, le_type, le_sector

def get_feature_matrix(df):
    """Return numeric feature matrix for recommendation engine."""
    features = ['property_type_enc', 'sector_enc', 'bhk', 'area_sqft',
                'floor', 'total_floors', 'age_years', 'parking',
                'gym', 'pool', 'garden', 'security', 'lift']
    df_enc, _, _ = encode_features(df)
    return df_enc[features].fillna(0)

def get_sectors(df):
    return sorted(df['sector'].unique().tolist())

def get_property_types(df):
    return sorted(df['property_type'].unique().tolist())

def format_price(price_lakhs):
    """Format price nicely."""
    if price_lakhs >= 100:
        return f"₹{price_lakhs/100:.2f} Cr"
    return f"₹{price_lakhs:.2f} L"
