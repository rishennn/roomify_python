import os
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from dotenv import load_dotenv

from models.user_model import User
from models.layout_model import Layout

# Загружаем переменные из .env
load_dotenv()

DATABASE_URI = os.getenv("DATABASE_URI")

async def connect_db():
    try:
        if not DATABASE_URI:
            raise ValueError("DATABASE_URI is missing from environment variables!")
            
        client = AsyncIOMotorClient(DATABASE_URI)
        
        # Автоматически берет имя базы "roomify" из строки подключения в .env
        db = client.get_default_database() 
            
        await init_beanie(database=db, document_models=[User, Layout])
        print("Database connected successfully to cloud Atlas...")
    except Exception as e:
        print(f"Database connection error: {e}")