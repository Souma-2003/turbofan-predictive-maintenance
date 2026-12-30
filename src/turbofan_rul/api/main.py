from fastapi import FastAPI
import pandas as pd

from turbofan_rul.api.schemas import (
    PredictionRequest,
    PredictionResponse
)

from turbofan_rul.models.loader import model, features


app = FastAPI(
    title="Turbofan Predictive Maintenance API",
    description="API for predicting the Remaining Useful Life (RUL) of turbofan engines.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Turbofan Predictive Maintenance API is running!"
    }


@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):

    input_data = request.model_dump()

    input_df = pd.DataFrame(
        [input_data],
        columns=features
    )

    prediction = model.predict(input_df)[0]

    return PredictionResponse(
        predicted_RUL=round(float(prediction), 2)
    )