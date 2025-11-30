# File: backend/app/main.py
from fastapi import FastAPI
from app.core import models, database
from app.api.routes import chat 

# 1. Create Tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Arjun AI Backend")

# 2. Connect the Chat Router
app.include_router(chat.router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"status": "online", "message": "Arjun AI is ready."}