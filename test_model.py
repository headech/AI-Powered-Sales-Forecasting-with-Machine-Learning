from src.model import train_model
import pandas as pd

def test_train_model():
    data = pd.DataFrame({
        "month": [1, 2, 3, 4],
        "sales": [200, 250, 300, 350]
    })
    model = train_model(data)
    assert model is not None