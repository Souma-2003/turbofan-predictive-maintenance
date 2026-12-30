from pydantic import BaseModel


class PredictionRequest(BaseModel):
    s_9_rolling_mean_5: float
    s_14_rolling_mean_5: float
    s_13_rolling_mean_5: float
    s_8_rolling_mean_5: float
    s_2_rolling_mean_5: float
    s_9_rolling_std_5: float
    s_11: float
    s_3_lag_1: float
    s_11_trend_5: float
    s_14_rolling_std_5: float

class PredictionResponse(BaseModel):
    predicted_RUL: float
    unit: str = "cycles"