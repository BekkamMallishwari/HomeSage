import pandas as pd
import numpy as np

np.random.seed(42)

sectors = [f"Sector {i}" for i in range(1, 51)]
property_types = ["Flat", "Villa", "Builder Floor", "Penthouse", "Studio"]
bhk_options = [1, 2, 3, 4, 5]
facing_options = ["North", "South", "East", "West", "North-East", "North-West"]
furnishing = ["Unfurnished", "Semi-Furnished", "Fully Furnished"]
amenities_list = [
    "Gym", "Swimming Pool", "Parking", "Security", "Power Backup",
    "Club House", "Garden", "Lift", "Intercom", "CCTV"
]

base_prices = {s: np.random.uniform(4000, 12000) for s in sectors}

records = []
n = 1000

for i in range(n):
    sector = np.random.choice(sectors)
    ptype = np.random.choice(property_types, p=[0.45, 0.20, 0.20, 0.05, 0.10])
    bhk = np.random.choice(bhk_options, p=[0.10, 0.30, 0.35, 0.15, 0.10])
    area = int(np.random.uniform(500 + bhk * 200, 800 + bhk * 500))
    face = np.random.choice(facing_options)
    furn = np.random.choice(furnishing)
    age = int(np.random.uniform(0, 20))
    floor = int(np.random.uniform(0, 25))
    total_floors = floor + int(np.random.uniform(1, 10))
    num_amenities = np.random.randint(2, 11)
    selected_amenities = np.random.choice(amenities_list, size=num_amenities, replace=False)
    amenities_str = ", ".join(selected_amenities)

    base = base_prices[sector]
    type_mult = {"Flat": 1.0, "Villa": 1.5, "Builder Floor": 0.85, "Penthouse": 1.8, "Studio": 0.7}
    furn_mult = {"Unfurnished": 1.0, "Semi-Furnished": 1.08, "Fully Furnished": 1.18}
    age_factor = max(0.7, 1.0 - age * 0.015)
    amenity_bonus = 1.0 + num_amenities * 0.02

    price_per_sqft = base * type_mult[ptype] * furn_mult[furn] * age_factor * amenity_bonus
    price = int(price_per_sqft * area * np.random.uniform(0.93, 1.07))

    records.append({
        "property_id": f"PROP{i+1:04d}",
        "sector": sector,
        "property_type": ptype,
        "bhk": bhk,
        "built_up_area": area,
        "facing": face,
        "furnishing_status": furn,
        "age_of_property": age,
        "floor": floor,
        "total_floors": total_floors,
        "num_amenities": num_amenities,
        "amenities": amenities_str,
        "price": price,
        "price_per_sqft": round(price / area, 2),
    })

from pathlib import Path

output_path = Path(__file__).resolve().parent / "properties.csv"
output_path.parent.mkdir(parents=True, exist_ok=True)
df = pd.DataFrame(records)
df.to_csv(output_path, index=False)
print(f"Dataset generated: {len(df)} records")
print(df.head())
