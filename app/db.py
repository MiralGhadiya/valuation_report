# app/db.py
import os
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from dotenv import load_dotenv

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
MONGODB_DB_NAME = os.getenv("MONGODB_DB_NAME", "desktop_valuation")

_client: AsyncIOMotorClient | None = None
_db: AsyncIOMotorDatabase | None = None


def get_client() -> AsyncIOMotorClient:
    global _client
    if _client is None:
        _client = AsyncIOMotorClient(MONGODB_URI)   # FIXED
    return _client


def get_db() -> AsyncIOMotorDatabase:
    global _db
    if _db is None:
        client = get_client()
        _db = client[MONGODB_DB_NAME]               # FIXED
    return _db


def close_client():
    global _client
    if _client is not None:
        _client.close()
        _client = None


async def save_valuation_request(data: dict) -> str:
    db = get_db()
    result = await db.valuation_requests.insert_one(data)
    return str(result.inserted_id)
