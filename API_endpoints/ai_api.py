# ai_api.py
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI(
    title="API IA",
    description="Communication IA ← Capteurs",
    version="1.0"
)

# -------------------------------------------------------------------
# Modèle des données reçues du serveur Capteurs
# -------------------------------------------------------------------
class SensorIndicators(BaseModel):
    accel_x: float
    accel_y: float
    accel_z: float
    
    gyro_x: float
    gyro_y: float
    gyro_z: float

    eye_closure_rate: float
    yawn_frequency: float
    distraction_level: float

    hand_grip_strength: float
    hands_on_wheel: bool

    proximity_distance: float

    speed: float
    latitude: float
    longitude: float

    timestamp: str

# -------------------------------------------------------------------
# Fonction IA prédéfinie (mock)
# -------------------------------------------------------------------
def compute_risk_score(data: SensorIndicators) -> float:
    """
    Prototype d’un modèle IA :
    Ici juste un exemple simplifié, sans traitement réel.
    """
    score = (
        data.eye_closure_rate * 0.4 +
        data.yawn_frequency * 0.3 +
        data.distraction_level * 0.3
    )

    # Ajout d’un effet vitesse + proximité d'obstacle
    score += data.speed * 0.01
    if data.proximity_distance < 1.0:
        score += 0.5   # danger immédiat

    # Score final limité entre 0 et 1
    return round(min(score, 1.0), 3)

# -------------------------------------------------------------------
# Endpoint : reçoit les indicateurs et renvoie score AI
# -------------------------------------------------------------------
@app.post("/ai_process")
def ai_process(data: SensorIndicators):
    risk_score = compute_risk_score(data)
    return {
        "status": "processed",
        "risk_score": risk_score,
        "timestamp_received": data.timestamp
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9000)
