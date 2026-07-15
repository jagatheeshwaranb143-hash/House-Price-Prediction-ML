# House Price Prediction — Flask Web App

A simple web app that serves a pre-trained **RandomForestRegressor** model
(scikit-learn, supervised learning) to predict house sale prices.
Frontend built with HTML, CSS, and vanilla JavaScript; backend built with
Flask.

## Project Structure

```
house_price_app/
├── app.py                 # Flask backend (loads model, /predict endpoint)
├── requirements.txt       # Python dependencies
├── model/
│   └── SalePrice3.pkl     # Trained RandomForestRegressor (joblib pickle)
├── templates/
│   └── index.html         # Main page
└── static/
    ├── css/
    │   └── style.css      # Styling
    └── js/
        └── script.js      # Form handling + fetch() calls to /predict
```

## Model Details

- **Algorithm:** RandomForestRegressor (300 trees, `min_samples_leaf=2`,
  `min_samples_split=5`, `random_state=42`)
- **Target:** `SalePrice`
- **Features (9, in this exact order):**
  1. `OverallQual` — Overall material/finish quality (1–10)
  2. `GrLivArea` — Above-ground living area (sq ft)
  3. `GarageArea` — Garage size (sq ft)
  4. `TotalBsmtSF` — Total basement area (sq ft)
  5. `1stFlrSF` — First floor area (sq ft)
  6. `YearBuilt` — Year the house was built
  7. `LotArea` — Lot size (sq ft)
  8. `GarageCars` — Garage capacity (number of cars)
  9. `FullBath` — Number of full bathrooms

> Note: the model file was saved with **joblib**, so it must be loaded with
> `joblib.load()`, not plain `pickle.load()`.

## Setup & Run

1. **Create a virtual environment (recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app:**
   ```bash
   python app.py
   ```

4. **Open in your browser:**
   ```
   http://127.0.0.1:5000
   ```

## API

### `POST /predict`

Request body (JSON):
```json
{
  "OverallQual": 7,
  "GrLivArea": 1710,
  "GarageArea": 480,
  "TotalBsmtSF": 856,
  "1stFlrSF": 856,
  "YearBuilt": 2003,
  "LotArea": 8450,
  "GarageCars": 2,
  "FullBath": 2
}
```

Response (200):
```json
{
  "success": true,
  "prediction": 194747.93,
  "formatted": "$194,747.93"
}
```

Response (400, validation error):
```json
{
  "success": false,
  "errors": { "OverallQual": "Value must be between 1 and 10." }
}
```

### `GET /health`
Simple health check confirming the model loaded correctly.

## Notes

- Server-side validation ranges are defined in `app.py` (`FEATURE_RULES`) and
  mirrored client-side in `templates/index.html`/`script.js` for instant
  feedback.
- If you retrain the model with different features, update `FEATURES` and
  `FEATURE_RULES` in `app.py`, and the corresponding form fields in
  `index.html`.
