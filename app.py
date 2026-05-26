from fastapi import FastAPI
import os

app = FastAPI()

# Accessing the secret from the environment variable
SECRET_VAL = os.getenv("MY_SECRET", "Default Value")
ENV_TYPE = os.getenv("APP_ENV", "dev")
DEBUG = True

@app.get("/")
def read_root():
    return {"message": f"Dev2 says hi from {ENV_TYPE}"}

@app.get("/debug")
def debug():
    return {"debug": DEBUG, "env": ENV_TYPE}

@app.get("/health")
def health():
    return {"status": "ok"}
