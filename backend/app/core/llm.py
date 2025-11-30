# File: backend/app/core/llm.py
from langchain_google_genai import ChatGoogleGenerativeAI
from app.core.config import settings

# UPDATED: Using "gemini-2.5-flash" because 1.5 is deprecated in your timeline
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=settings.GOOGLE_API_KEY,
    temperature=0.7,
    convert_system_message_to_human=True
)

print("✅ Gemini 2.5 Flash Connected")