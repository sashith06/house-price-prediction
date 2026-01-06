from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Allow requests from React frontend

# Load model and preprocessor
model = joblib.load("house_price_model.pkl")
preprocessor = joblib.load("preprocessor.pkl")


@app.route("/", methods=["GET"])
def home():
    return "House Price Prediction API is running!"


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    # Convert incoming JSON to DataFrame
    input_data = pd.DataFrame([{
        "Location": data["location"],
        "Bedrooms": data["bedrooms"],
        "Bathrooms": data["bathrooms"],
        "Area_sqft": data["area_sqft"],
        "House_Age": data["house_age"]
    }])

    # Preprocess input
    processed_data = preprocessor.transform(input_data)

    # Predict
    prediction = model.predict(processed_data)[0]

    return jsonify({
        "predicted_price_lkr": round(prediction, 2)
    })


if __name__ == "__main__":
    app.run(debug=True)
