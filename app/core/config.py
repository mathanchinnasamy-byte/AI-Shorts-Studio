from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

# -----------------------------
# BASE DIRECTORIES
# -----------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

ASSETS_DIR = BASE_DIR / "assets"

OUTPUT_DIR = BASE_DIR / "output"

VIDEO_DIR = OUTPUT_DIR / "videos"
IMAGE_DIR = OUTPUT_DIR / "images"
AUDIO_DIR = OUTPUT_DIR / "audio"
THUMBNAIL_DIR = OUTPUT_DIR / "thumbnails"

# Create folders automatically
for folder in [
    OUTPUT_DIR,
    VIDEO_DIR,
    IMAGE_DIR,
    AUDIO_DIR,
    THUMBNAIL_DIR,
]:
    folder.mkdir(parents=True, exist_ok=True)

# -----------------------------
# API KEYS
# -----------------------------

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")