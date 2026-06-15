import os
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from dotenv import load_dotenv

from config.db import connect_db
from routes.index_router import router as index_router

# Загружаем переменные из .env перед стартом приложения
load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_db()
    yield

app = FastAPI(lifespan=lifespan)

# CORS открыт для работы с фронтендом
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(index_router, prefix="")

if __name__ == "__main__":
    port = int(os.getenv("PORT", 4444))
    # Мы говорим уヴィкорну искать объект app внутри файла app.py
    uvicorn.run("app:app", host="0.0.0.0", port=port, reload=True)