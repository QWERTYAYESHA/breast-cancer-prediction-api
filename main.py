
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib

app = FastAPI(title="Breast Cancer Prediction API")

# Load trained model
data = joblib.load("model.joblib")

model = data["model"]
feature_names = data["feature_names"]
sample_features = data["sample_features"]
target_names = data["target_names"]


class PredictionInput(BaseModel):
    features: list[float]


@app.get("/")
def home():
    return {"message": "Breast Cancer Prediction API is running"}


@app.get("/sample")
def get_sample():
    return {
        "features": sample_features
    }


@app.post("/predict")
def predict(input_data: PredictionInput):

    if len(input_data.features) != len(feature_names):
        raise HTTPException(
            status_code=400,
            detail=f"Expected {len(feature_names)} features"
        )

    prediction = model.predict([input_data.features])[0]

    return {
        "prediction": int(prediction),
        "result": target_names[prediction],
        "message": "Prediction successful"
    }
