import pandas as pd
from sklearn.linear_model import LinearRegression

# Train a simple sales forecasting model
def train_model(data: pd.DataFrame):
    X = data[["month"]]
    y = data["sales"]
    model = LinearRegression()
    model.fit(X, y)
    return model

# Predict sales for a given month
def predict_sales(model, month: int):
    prediction = model.predict([[month]])
    return float(prediction[0])

# Quick test if run directly
if _name_ == "_main_":
    data = pd.DataFrame({
        "month": [1, 2, 3, 4, 5, 6],
        "sales": [200, 220, 250, 270, 300, 330]
    })
    model = train_model(data)
    print("Predicted sales for month 7:", predict_sales(model, 7))