import os
from dotenv import load_dotenv

load_dotenv()

LLM_MODEL = "llama3"

OLLAMA_URL = "http://localhost:11434/api/chat"

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "orb_ai")

APP_NAME = "ORB AI Companion"
APP_VERSION = "1.0"