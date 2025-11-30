# File: backend/check_models.py
import google.generativeai as genai
import os
from dotenv import load_dotenv

# 1. Load the API Key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ Error: No API Key found in .env file!")
    exit()

print(f"🔑 Using API Key: {api_key[:5]}...{api_key[-5:]}")

# 2. Configure Google AI
try:
    genai.configure(api_key=api_key)
    
    print("\n📡 Connecting to Google AI to fetch available models...")
    models = list(genai.list_models())
    
    print("\n✅ SUCCESS! Here are the models your key can use:")
    found_chat_model = False
    for m in models:
        # We only care about models that can 'generateContent' (Chat models)
        if 'generateContent' in m.supported_generation_methods:
            print(f"   - {m.name}")
            found_chat_model = True

    if not found_chat_model:
        print("\n⚠️  WARNING: Your key is valid, but it has no Chat models enabled.")
        
except Exception as e:
    print(f"\n❌ CRITICAL ERROR: {e}")
    print("This usually means the API Key is invalid or copied incorrectly.")