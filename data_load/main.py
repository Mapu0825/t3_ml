from pathlib import Path

import pandas as pd
from fastapi import FastAPI

app = FastAPI(title="API de ventas")

# Lee el CSV que está en la carpeta data/, al lado de este archivo
CSV_PATH = Path(__file__).parent / "data" / "dataset_ventas.csv"


@app.get("/")
def inicio():
    return {"mensaje": "API de ventas funcionando. Usa /ventas o /docs"}


@app.get("/ventas")
def ventas():
    df = pd.read_csv(CSV_PATH)
    df = df.astype(object).where(df.notna(), None)  # NaN -> null en el JSON
    return df.to_dict(orient="records")