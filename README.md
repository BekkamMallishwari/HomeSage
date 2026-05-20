# 🏠 HomeSage — Smart Real Estate Intelligence Platform

> AI-powered price prediction · analytics dashboard · recommendation engine

---

## 🚀 Quick Start

### 1. Activate the Python environment
```bash
cd HomeSage
source .venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Generate Dataset & Train the Model
```bash
python data/generate_data.py
python models/train_model.py
```

### 4. Run the App
```bash
streamlit run pages/price_predictor.py
```

Open **http://localhost:8501** in your browser. Use the built-in Streamlit page navigation to switch between the predictor, analytics, and recommendations pages.

---

## 🛠️ What Was Fixed

- Resolved a hardcoded output path in `data/generate_data.py` so the dataset now saves to `data/properties.csv` inside the project.
- Added robust relative path handling in `models/train_model.py` so model artifacts save cleanly under `models/`.
- Improved `utils/helpers.py` to resolve model artifact paths relative to the project and give clear missing-file messages.
- Replaced incompatible `st.page_link` calls with stable sidebar labels for the installed Streamlit version.
- Verified model training and app startup successfully in the local virtual environment.

---

## 📁 Project Structure

```
HomeSage/
├── data/
│   ├── generate_data.py        ← Synthetic dataset generator
│   └── properties.csv          ← Generated property dataset
├── models/
│   ├── train_model.py          ← Training and artifact generation
│   ├── model.pkl               ← Saved regression model
│   ├── encoders.pkl            ← Saved label encoders
│   ├── sim_matrix.pkl          ← Saved recommendation similarity matrix
│   ├── feature_cols.pkl        ← Saved feature column list
│   └── df.pkl                  ← Saved processed DataFrame
├── pages/
│   ├── price_predictor.py      ← Main Streamlit prediction UI
│   ├── analytics.py            ← Market analytics dashboard
│   └── recommendations.py      ← Property similarity recommender
├── utils/
│   └── helpers.py              ← Shared load/predict utilities
├── requirements.txt
└── README.md
```

---

## ✨ Core Features

- 🔍 Price prediction UI with confidence range
- 📊 Analytics dashboard with interactive Plotly charts
- 🧠 Property recommendation engine using cosine similarity
- 🎨 Dark luxury UI theme with gold accents
- 🔧 Dynamic filtering by type, BHK, sector, and price range

---

## 🚀 Notes

- The app is currently verified to start successfully at `http://localhost:8501`.
- If model artifacts are missing, rerun `python models/train_model.py` after generating the data.
- For deployment, ensure the working directory is the project root so relative paths resolve correctly.
