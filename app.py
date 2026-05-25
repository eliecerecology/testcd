from fastapi import FastAPI
import os

app = FastAPI()

# Accessing the secret from the environment variable
SECRET_VAL = os.getenv("MY_SECRET", "Default Value")
ENV_TYPE = os.getenv("APP_ENV", "dev")

@app.get("/")
def read_root():
    return {"message": f"Hello from {ENV_TYPE}: {SECRET_VAL}"}