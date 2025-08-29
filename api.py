from flask import Flask, request, jsonify
import pandas as pd
from src.model import train_model, predict_sales

app = Flask(_name_)

# Example training data
data = pd.DataFrame({
    "month": [1, 2, 3, 4, 5, 6],
    "sales": [200, 220, 250, 270, 300, 330]
})
model = train_model(data)

@app.route("/")
def home():
    return "AI-Powered Sales Forecasting API is running!"

@app.route("/predict", methods=["GET"])
def predict():
    try:
        month = int(request.args.get("month"))
        result = predict_sales(model, month)
        return jsonify({"month": month, "predicted_sales": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if _name_ == "_main_":
    app.run(host="0.0.0.0", port=5000, debug=True)