from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

# Import routers
from routes.chat_routes import router as chat_router
from routes.proactive_routes import router as proactive_router

# Import TTS service
from services.tts_service import generate_voice


# Create FastAPI app
app = FastAPI(
    title="UniAI Assistant",
    description="AI Voice Assistant Backend for Shoolini University",
    version="1.0"
)


# CORS (allow frontend access)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include routers
app.include_router(chat_router)
app.include_router(proactive_router)


# Root endpoint
@app.get("/")
def root():
    return {"message": "UniAI Backend Running"}


# Health check
@app.get("/health")
def health():
    return {"status": "ok"}


# Request model for TTS
class SpeakRequest(BaseModel):
    text: str


# Text-to-speech endpoint
@app.post("/speak")
async def speak(data: SpeakRequest):

    if not data.text:
        return {"error": "No text provided"}

    audio_file = await generate_voice(data.text)

    return FileResponse(
        audio_file,
        media_type="audio/mpeg",
        filename="response.mp3"
    )