import os
from datetime import datetime
from pathlib import Path
from fastapi.middleware.cors import CORSMiddleware
import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

MODEL_PATH = Path(__file__).resolve().parent / "model" / "linear_model.joblib"
model = joblib.load(MODEL_PATH)

app = FastAPI(title="Predicción de precios de vivienda")

# "Base de datos" en memoria (se borra al reiniciar el servidor)
historial: list[dict] = []


class PredictRequest(BaseModel):
    superficie_m2: float = Field(gt=0, description="Superficie en metros cuadrados")


class PredictResponse(BaseModel):
    superficie_m2: float
    precio_estimado: float
    fecha: datetime


@app.post("/predict", response_model=PredictResponse)
def predict(data: PredictRequest):
    precio = float(model.predict([[data.superficie_m2]])[0])
    resultado = {
        "superficie_m2": data.superficie_m2,
        "precio_estimado": round(precio, 2),
        "fecha": datetime.now(),
    }
    historial.append(resultado)
    return resultado


@app.get("/predictions", response_model=list[PredictResponse])
def list_predictions():
    return historial

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:8001", "http://localhost:8001", *[o for o in os.environ.get("FRONTEND_URL", "").split(",") if o]],
    allow_methods=["*"],
    allow_headers=["*"],
)

