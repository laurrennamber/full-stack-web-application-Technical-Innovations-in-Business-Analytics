
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional


app = FastAPI(title="Week 1 Mini API")

# Serve static files safely
class EchoIn(BaseModel):
    text: str
    mood: Optional[str] = None

@app .get("/")

def home():
    return FileResponse("static/index.html")

app .get("/health")

def health():
    return {"status": "ok"}

app .get("/api/message")

def message():
    return {"message": "Hello from Fast API!"}