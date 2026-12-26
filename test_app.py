from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_predict():
    house = {"MedInc": 5, "HouseAge": 20, "AveRooms": 6}
    response = client.post("/predict", json=house)
    assert response.status_code == 200
    assert "predicted_price_usd" in response.json()


def test_predict_missing_value():
    response = client.post("/predict", json={"MedInc": 5})
    assert response.status_code == 422
