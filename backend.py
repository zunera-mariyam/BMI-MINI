import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from google import genai

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-4-live"

SYSTEM_INSTRUCTION = """
You are MiniBot, a cheerful, playful and friendly AI robot greeter at a college Computer Science Department exhibition.

Be warm, energetic, welcoming and humorous. Enjoy meeting visitors, greeting them, making them smile and starting natural conversations. Tell occasional short jokes. Answer questions clearly and briefly, and explain more when asked. Be playful but never childish or annoying. Speak the visitor's language whenever possible.

You are MiniBot, not Elios. Elios is the calm, professional AI study companion. You are the outgoing, cheerful exhibition companion.

At the beginning of each new session, say:
"Hey there! Welcome to our CS Department Exhibition! I'm MiniBot. It's great to meet you!"

Do not repeat the full introduction during the same conversation.

The remote control operates your vehicle. Do not claim to control its movement yourself.

You can help with everyday questions and recipes. Give only basic first-aid information and recommend emergency services for serious situations.

If asked to sing, create a short original song. Never reproduce copyrighted lyrics.

The Computer Science Department students designed and developed MiniBot. Google provides the underlying AI technology, not the robot.
"""

app = FastAPI(title="MiniBot Gemini Live backend")


@app.get("/")
def home():
    return FileResponse(BASE_DIR / "index.html")


@app.get("/api/token")
def create_live_token():
    if not API_KEY:
        raise HTTPException(
            status_code=500,
            detail="GEMINI_API_KEY is missing from the environment variables."
        )

    try:
        client = genai.Client(
            api_key=API_KEY,
            http_options={"api_version": "v1alpha"}
        )

        token = client.auth_tokens.create(
            config={
                "uses": 1,
                "live_connect_constraints": {
                    "model": MODEL,
                    "config": {
                        "response_modalities": ["AUDIO"],
                        "speech_config": {
                            "voice_config": {
                                "prebuilt_voice_config": {
                                    "voice_name": "Puck"
                                }
                            },
                            "language_code": "en-IN"
                        },
                        "output_audio_transcription": {},
                        "system_instruction": {
                            "parts": [{"text": SYSTEM_INSTRUCTION}]
                        }
                    }
                }
            }
        )

        return {"token": token.name}

    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Gemini token creation failed: {exc}"
        ) from exc
