# File: backend/app/core/database.py
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import chromadb

# --- 1. SQLITE SETUP (Structured Data) ---
SQL_DB_URL = "sqlite:///./data/arjun.db"

engine = create_engine(
    SQL_DB_URL, 
    connect_args={"check_same_thread": False} 
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- 2. CHROMADB SETUP (Vector Memory) ---
CHROMA_DB_PATH = "./data/chroma_db"
if not os.path.exists(CHROMA_DB_PATH):
    os.makedirs(CHROMA_DB_PATH)

chroma_client = chromadb.PersistentClient(path=CHROMA_DB_PATH)
# This creates the collection where Arjun will store memories
memory_collection = chroma_client.get_or_create_collection(name="arjun_memory")

print("✅ Databases Configured")