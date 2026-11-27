from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.routes import upload, chat

app = FastAPI(
    title="AI PDF Chatbot API",
    description="Chat with your PDF documents using AI",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload.router, prefix="/api", tags=["PDF Upload"])
app.include_router(chat.router, prefix="/api", tags=["Chat"])


@app.get("/")
def home():
    return {
        "message": "AI PDF Chatbot API is running!"
    }