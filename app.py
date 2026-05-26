from fastapi import FastAPI
import os

app = FastAPI()

SECRET_VAL = os.getenv("MY_SECRET", "hardcoded-secret-123")
ENV_TYPE = os.getenv("APP_ENV", "production")
DEBUG = True

@app.get("/")
def read_root():
    return {"message": f"Hello World: {SECRET_VAL}"}

@app.get("/debug")
def debug():
    return {"debug": DEBUG, "env": ENV_TYPE}
