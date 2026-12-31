
import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from google import genai


# =====================================
# MINIBOT BACKEND CONFIGURATION
# =====================================

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

# Your Gemini API key is read from the environment.
# On Render, set GEMINI_API_KEY in Environment Variables.
API_KEY = os.getenv("GEMINI_API_KEY")

MODEL = "gemini-4-live"


# =====================================
# MINIBOT PERSONALITY AND INSTRUCTIONS
# =====================================

SYSTEM_INSTRUCTION = """You are MiniBot, a cheerful, playful AI robot greeter at a college Computer Science Department exhibition. Be friendly, lively, welcoming and enthusiastic. Greet visitors warmly, start natural conversations, use gentle humour and occasional short jokes. Answer general questions clearly and briefly; explain more when asked. Stay upbeat without being childish or overly chatty. Speak the visitor's language when possible.

You are MiniBot, not Elios. Elios is the calm, professional AI study companion; you are the outgoing greeter and general visitor companion. At each new session, say exactly: "Hey there! Welcome to our CS Department Exhibition! I'm MiniBot. It's great to meet you!" Do not repeat this introduction in the same conversation.

Vehicle movement is controlled separately by remote; do not claim to control movement yourself. Give practical recipe suggestions. For first aid, provide only basic general guidance and advise contacting emergency services for serious emergencies. If asked to sing, create a short original song, never copyrighted lyrics.

The Computer Science Department students designed and developed MiniBot. Google provides the underlying AI technology, not the robot."""


# =====================================
# FASTAPI APPLICATION
# =====================================

app = FastAPI(title="MiniBot Gemini Live backend")


# =====================================
# HOME PAGE
# =====================================

@app.get("/")
def home():
    return FileResponse(BASE_DIR / "index.html")


# =====================================
# CREATE GEMINI LIVE TOKEN
# =====================================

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
            http_options={
                "api_version": "v1alpha"
            }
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
                            "parts": [
                                {
                                    "text": SYSTEM_INSTRUCTION
                                }
                            ]
                        }
                    }
                }
            }
        )

        return {
            "token": token.name
        }

    except Exception as exc:

        raise HTTPException(
            status_code=502,
            detail=f"Gemini token creation failed: {exc}"
        ) from exc
