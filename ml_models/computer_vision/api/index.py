import base64
from pathlib import Path

import cv2
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Detector de rostros")

# El modelo XML va junto a este archivo, dentro de api/
CASCADE_PATH = Path(__file__).parent / "haarcascade_frontalface_alt.xml"
face_cascade = cv2.CascadeClassifier(str(CASCADE_PATH))


class ImagenIn(BaseModel):
    image: str  # imagen en base64 (con o sin el prefijo "data:image/...;base64,")


def detect_faces(img_bgr):
    """Recibe una imagen BGR (OpenCV) y devuelve la lista de rostros [x, y, w, h]."""
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(40, 40)
    )
    return [[int(x), int(y), int(w), int(h)] for (x, y, w, h) in faces]


@app.get("/api/health")
def health():
    return {"status": "ok", "modelo_cargado": not face_cascade.empty()}


@app.post("/api/detect")
def detect(data: ImagenIn):
    if face_cascade.empty():
        raise HTTPException(status_code=500, detail="No se pudo cargar el modelo XML")
    try:
        b64 = data.image.split(",", 1)[-1]
        raw = np.frombuffer(base64.b64decode(b64), dtype=np.uint8)
        img = cv2.imdecode(raw, cv2.IMREAD_COLOR)
    except Exception:
        img = None
    if img is None:
        raise HTTPException(status_code=400, detail="Imagen no válida")

    faces = detect_faces(img)
    h, w = img.shape[:2]
    return {"width": w, "height": h, "count": len(faces), "faces": faces}
