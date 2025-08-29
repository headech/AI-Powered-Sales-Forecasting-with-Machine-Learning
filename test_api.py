from src.api import app

def test_api_route():
    client = app.test_client()
    response = client.get('/predict?month=5')
    assert response.status_code == 200