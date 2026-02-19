from fastapi import FastAPI
import os
import time

app = FastAPI()

APP_MODE = os.getenv("APP_MODE", "dev")
SECRET_VALUE = os.getenv("SECRET_VALUE", "none")

@app.get("/")
def root():
    return {
        "message": "Hello from Kubernetes!",
        "mode": APP_MODE,
        "secret_loaded": bool(SECRET_VALUE)
    }

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/work")
def cpu_work():
    # simulate CPU load
    start = time.time()
    while time.time() - start < 5:
        pass
    return {"status": "CPU work done"}
