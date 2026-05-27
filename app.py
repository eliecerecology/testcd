from fastapi import FastAPI
from pydantic import BaseModel
import httpx
import os

app = FastAPI()

SECRET_VAL = os.getenv("MY_SUPER_SECRET", "no secret detected")
ENV_TYPE = os.getenv("APP_ENV", "production")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")


class ChatRequest(BaseModel):
    prompt: str


@app.get("/")
def read_root():
    return {"message": f"[APP] Hello from {SECRET_VAL}"}


@app.post("/chat")
def chat(request: ChatRequest):
    response = httpx.post(
        f"{OLLAMA_URL}/api/generate",
        json={"model": "phi", "prompt": request.prompt, "stream": False},
        timeout=60,
    )
    response.raise_for_status()
    return {"response": response.json()["response"]}
