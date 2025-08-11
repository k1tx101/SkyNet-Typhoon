import os
from dotenv import load_dotenv

load_dotenv()  # Load from .env if present

# LLM / API
API_KEY = os.getenv("API_KEY", "")
BASE_URL = os.getenv("BASE_URL", "https://api.opentyphoon.ai/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "typhoon-v2-70b-instruct")

# Google Custom Search
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
SEARCH_ENGINE_ID = os.getenv("SEARCH_ENGINE_ID", "")

# Languages & audio
SPEECH_LANG = os.getenv("SPEECH_LANG", "th-TH")
TTS_LANG = os.getenv("TTS_LANG", "th")
# speed as float; default 1.8 if not set or invalid
try:
    TTS_SPEED = float(os.getenv("TTS_SPEED", "1.8"))
except ValueError:
    TTS_SPEED = 1.8
