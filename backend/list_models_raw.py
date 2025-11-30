# File: backend/list_models_raw.py
import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ No API Key found.")
    exit()

print(f"🔑 Checking models for Key: {api_key[:5]}...")

url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"

try:
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        print("\n✅ AVAILABLE MODELS (Copy one of these exact names):")
        print("-" * 50)
        for model in data.get('models', []):
            # We only want models that can chat (generateContent)
            if "generateContent" in model.get('supportedGenerationMethods', []):
                # The name usually looks like "models/gemini-pro"
                print(f"👉 {model['name']}")
        print("-" * 50)
    else:
        print(f"❌ Error fetching models: {response.status_code}")
        print(response.text)

except Exception as e:
    print(f"❌ Connection Error: {e}")