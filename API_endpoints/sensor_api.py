# sensor_api.py
from fastapi import FastAPI
from pydantic import BaseModel
import requests
import uvicorn

app = FastAPI(
    title="API Capteurs",
    description="Communication Capteurs → IA",
    version="1.0"
)

# -------------------------------------------------------------------
# Modèle des indicateurs envoyés au serveur IA
# -------------------------------------------------------------------
class SensorIndicators(BaseModel):
    # Accéléromètre
    accel_x: float
    accel_y: float
    accel_z: float
    
    # Gyroscope
    gyro_x: float
    gyro_y: float
    gyro_z: float

    # Vision (déjà traitée)
    eye_closure_rate: float
    yawn_frequency: float
    distraction_level: float

    # Volant
    hand_grip_strength: float
    hands_on_wheel: bool

    # Ultrasons
    proximity_distance: float

    # GPS
    speed: float
    latitude: float
    longitude: float

    timestamp: str

# -------------------------------------------------------------------
# Fonction mock qui simule les capteurs
# -------------------------------------------------------------------
def get_sensor_indicators() -> dict:
    """
    Fonction prédéfinie : retourne des données fictives des capteurs.
    Aucun traitement réel.
    """
    return {
        "accel_x": 0.12, "accel_y": -0.04, "accel_z": 9.81,
        "gyro_x": 0.03, "gyro_y": 0.02, "gyro_z": 0.01,
        "eye_closure_rate": 0.2,
        "yawn_frequency": 0.1,
        "distraction_level": 0.3,
        "hand_grip_strength": 0.75,
        "hands_on_wheel": True,
        "proximity_distance": 2.5,
        "speed": 54.7,
        "latitude": 36.8065,
        "longitude": 10.1815,
        "timestamp": "2025-11-16 14:50"
    }

# -------------------------------------------------------------------
# Endpoint : envoi vers IA
# -------------------------------------------------------------------
@app.get("/send_to_ai")
def send_to_ai():
    data = get_sensor_indicators()
    IA_SERVER_URL = "http://localhost:9000/ai_process"
    response = requests.post(IA_SERVER_URL, json=data)

    return {
        "status": "sent",
        "sensor_data": data,
        "ai_response": response.json()
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
