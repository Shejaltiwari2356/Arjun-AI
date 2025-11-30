# File: backend/app/services/memory_service.py
from app.core.database import memory_collection
import uuid
from datetime import datetime

def save_fact(text: str):
    """Saves a piece of information to Arjun's Long-Term Memory"""
    
    # We create a unique ID for every memory
    fact_id = str(uuid.uuid4())
    timestamp = datetime.now().isoformat()
    
    # ChromaDB automatically converts text -> vector embeddings
    memory_collection.add(
        documents=[text],
        metadatas=[{"type": "fact", "timestamp": timestamp}],
        ids=[fact_id]
    )
    return f"Memory saved: {text}"

def get_relevant_context(query: str, n_results=2):
    """Retrieves the most relevant facts for a given question"""
    
    results = memory_collection.query(
        query_texts=[query],
        n_results=n_results
    )
    
    # If no memories found, return empty string
    if not results['documents'] or not results['documents'][0]:
        return ""
        
    # Combine found memories into a single string
    context_str = "\n".join(results['documents'][0])
    return context_str