"""
House Price Prediction - Flask Backend
Loads a pre-trained RandomForestRegressor (joblib pickle) and serves
predictions to the HTML/CSS/JS frontend.
"""

from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import pandas as pd
import os
import mimetypes

# Fix Windows MIME type registry issue for CSS and JS files
mimetypes.add_type('text/css', '.css')
mimetypes.add_type('application/javascript', '.js')

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Load the trained model once at startup
# ---------------------------------------------------------------------------
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model", "SalePrice3.pkl")
model = joblib.load(MODEL_PATH)

# Feature order MUST match how the model was trained
FEATURES = [
    "OverallQual",
    "GrLivArea",
    "GarageArea",
    "TotalBsmtSF",
    "1stFlrSF",
    "YearBuilt",
    "LotArea",
    "GarageCars",
    "FullBath",
]

# Basic sane ranges used for simple server-side validation
FEATURE_RULES = {
    "OverallQual": {"type": int, "min": 1, "max": 10},
    "GrLivArea": {"type": float, "min": 100, "max": 10000},
    "GarageArea": {"type": float, "min": 0, "max": 2000},
    "TotalBsmtSF": {"type": float, "min": 0, "max": 6000},
    "1stFlrSF": {"type": float, "min": 100, "max": 6000},
    "YearBuilt": {"type": int, "min": 1800, "max": 2026},
    "LotArea": {"type": float, "min": 500, "max": 250000},
    "GarageCars": {"type": int, "min": 0, "max": 5},
    "FullBath": {"type": int, "min": 0, "max": 6},
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True) or {}
    values = []
    errors = {}

    for feat in FEATURES:
        rule = FEATURE_RULES[feat]
        raw = data.get(feat, None)

        if raw is None or str(raw).strip() == "":
            errors[feat] = "This field is required."
            continue

        try:
            val = rule["type"](raw)
        except (ValueError, TypeError):
            errors[feat] = "Enter a valid number."
            continue

        if val < rule["min"] or val > rule["max"]:
            errors[feat] = f"Value must be between {rule['min']} and {rule['max']}."
            continue

        values.append(val)

    if errors:
        return jsonify({"success": False, "errors": errors}), 400

    X = pd.DataFrame([values], columns=FEATURES)
    prediction = model.predict(X)[0]

    return jsonify({
        "success": True,
        "prediction": round(float(prediction), 2),
        "formatted": f"${prediction:,.2f}",
    })


@app.route("/health")
def health():
    return jsonify({"status": "ok", "model_loaded": model is not None})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
