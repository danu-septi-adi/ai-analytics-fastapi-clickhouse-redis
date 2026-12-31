from fastapi import FastAPI

app = FastAPI(title="Compastian Machine Learning Service", version="1.0.0")


@app.get("/health/live")
def live():
    return {"status": "ok", "service": "ml-service"}


@app.get("/health/ready")
def ready():
    return {"status": "ready", "service": "ml-service"}
