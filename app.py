from fastapi import FastAPI
import os

app = FastAPI()

# Accessing the secret from the environment variable
SECRET_VAL = os.getenv("MY_SECRET", "prod-secret")
ENV_TYPE = os.getenv("APP_ENV", "production")

@app.get("/")
def read_root():
    return {"message": f"[APP] Hello from {ENV_TYPE}"}
