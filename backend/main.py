
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from pathlib import Path
import pandas as pd
import joblib

from database import save_prediction, get_predictions


app = FastAPI(title="SolarYield API", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR.parent / "models" / "solar_model.pkl"

model = joblib.load(MODEL_PATH)


class SolarInput(BaseModel):
    irradiance_w_m2: float = Field(ge=0)
    temperature_c: float
    humidity_percent: float = Field(ge=0, le=100)
    wind_speed_m_s: float = Field(ge=0)
    panel_capacity_kw: float = Field(gt=0)
    sunshine_hours: float = Field(ge=0, le=24)
    cloud_cover_percent: float = Field(ge=0, le=100)


@app.get("/")
def home():
    return {
        "status": "online",
        "message": "SolarYield API is running"
    }


@app.post("/predict")
def predict(data: SolarInput):

    input_data = data.model_dump()

    input_df = pd.DataFrame([input_data])

    prediction = model.predict(input_df)

    predicted_energy = max(0, round(float(prediction[0]), 2))

    save_prediction(input_data, predicted_energy)

    return {
        "success": True,
        "predicted_energy_kwh": predicted_energy,
        "message": "Prediction generated successfully"
    }


@app.get("/history")
def history():

    records = get_predictions()

    return {
        "total_predictions": len(records),
        "history": records
    }


@app.delete("/history")
def clear_history():

    from database import clear_predictions

    clear_predictions()

    return {
        "success": True,
        "message": "Prediction history cleared"
    }
