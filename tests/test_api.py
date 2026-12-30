from fastapi.testclient import TestClient

from turbofan_rul.api.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "Turbofan Predictive Maintenance API is running!"
    }

def test_predict():
    payload = {
        "s_9_rolling_mean_5": 9050.324,
        "s_14_rolling_mean_5": 8132.032,
        "s_13_rolling_mean_5": 2388.064,
        "s_8_rolling_mean_5": 2388.082,
        "s_2_rolling_mean_5": 642.266,
        "s_9_rolling_std_5": 5.2008,
        "s_11": 47.23,
        "s_3_lag_1": 1585.72,
        "s_11_trend_5": -0.11,
        "s_14_rolling_std_5": 3.30294
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    data = response.json()

    assert "predicted_RUL" in data
    assert isinstance(data["predicted_RUL"], float)
    assert data["unit"] == "cycles"


def test_predict_invalid_input():
    payload = {
        "s_9_rolling_mean_5": 9050.324
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422