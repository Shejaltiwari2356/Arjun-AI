# File: backend/test_key_raw.py
import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ No API Key found.")
    exit()

print(f"🔑 Testing Key: {api_key[:5]}...")

# 1. Test "gemini-1.5-flash"
url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"
data = {
    "contents": [{"parts": [{"text": "Hello, are you awake?"}]}]
}

try:
    print("\n📡 Sending Raw Request to Gemini 1.5 Flash...")
    response = requests.post(url, json=data)
    
    if response.status_code == 200:
        print("✅ SUCCESS! Your API Key works.")
        print("🤖 Reply:", response.json()['candidates'][0]['content']['parts'][0]['text'])
    else:
        print(f"❌ FAILED. Status Code: {response.status_code}")
        print("⚠️ Error Details:", response.text)

except Exception as e:
    print(f"❌ Connection Error: {e}")