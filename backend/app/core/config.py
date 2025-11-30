# File: backend/app/core/config.py
import os
from dotenv import load_dotenv

# Load the .env file
load_dotenv()

class Settings:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    if not GOOGLE_API_KEY:
        raise ValueError("❌ GOOGLE_API_KEY missing! Did you create the .env file?")

settings = Settings()