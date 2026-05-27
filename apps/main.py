from fastapi import FastAPI
from state import VehicleState

app = FastAPI()
vehicle = VehicleState()

@app.get("/")
def root():
    return {"status": "state machine running"}

@app.post("/event")
def event(distance: int, turn: str):

    state = vehicle.update(distance, turn)

    return {
        "distance": distance,
        "turn": turn,
        "state": state,
        "active_turn": vehicle.current_turn
    }
