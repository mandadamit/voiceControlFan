from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

fan_state = {
    "status": "OFF",
    "speed": 0
}

@app.get('/fan/status')
def get_status():
    return fan_state

@app.post('/fan/on')
def fan_on():
    fan_state["status"] = "ON"
    fan_state["speed"] = 1  # Default speed when turned on
    return fan_state

@app.post('/fan/off')
def fan_off():
    fan_state["status"] = "OFF"
    fan_state["speed"] = 0  # Default speed when turned on
    return fan_state

@app.post('/fan/speed/{speed}')
def set_speed(speed: int):
    if fan_state["status"] == "OFF":
        return {"error": "Fan is off. Please turn it on before setting speed."}
    
    if speed < 0 or speed > 5:
        return {"error": "Speed must be between 0 and 5."}
    
    fan_state["speed"] = speed
    fan_state["status"] = "ON"
    return fan_state
