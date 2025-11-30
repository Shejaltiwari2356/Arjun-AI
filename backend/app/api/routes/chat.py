# File: backend/app/api/routes/chat.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.core.llm import llm
from app.core.prompts import chat_prompt
from langchain_core.output_parsers import StrOutputParser
from app.services.memory_service import save_fact, get_relevant_context

router = APIRouter()

class UserRequest(BaseModel):
    message: str

arjun_chain = chat_prompt | llm | StrOutputParser()

@router.post("/chat")
async def chat_with_arjun(request: UserRequest):
    try:
        user_msg = request.message
        print(f"\n📨 User Message: {user_msg}") # DEBUG LOG
        
        # 1. SAVE Logic
        if "note that" in user_msg.lower() or "remember that" in user_msg.lower():
            save_fact(user_msg)
            print("💾 Memory Saved to ChromaDB") # DEBUG LOG
            return {
                "user": user_msg,
                "arjun": "Noted! Maine ye baat apni permanent memory mein save kar li hai. 🧠"
            }

        # 2. READ Logic
        context = get_relevant_context(user_msg)
        print(f"🔍 Database Found: [{context}]") # DEBUG LOG - THIS IS CRITICAL
        
        # 3. ANSWER Logic
        response = arjun_chain.invoke({
            "user_message": user_msg,
            "context": context 
        })
        
        return {
            "user": user_msg,
            "arjun": response
        }
    except Exception as e:
        print(f"❌ Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))