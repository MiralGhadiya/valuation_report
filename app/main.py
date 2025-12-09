# app/main.py
import os
import sys
import asyncio
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from .routes.valuation import router as valuation_router

from .db import get_db, close_client
from fastapi.middleware.cors import CORSMiddleware

if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

app = FastAPI(
    title="Desktop Valuation API",
    version="0.1.0",
    description="Instant AI-powered desktop valuation backend (FastAPI + MongoDB).",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],    # allow all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

frontend_dir = os.path.join(os.path.dirname(__file__), "templates")
app.mount("/frontend", StaticFiles(directory=frontend_dir, html=True), name="frontend")

@app.get("/", response_class=HTMLResponse)
async def serve_index():
    # open / -> index.html in that directory
    with open(os.path.join(frontend_dir, "index.html"), "r", encoding="utf-8") as f:
        return f.read()

@app.on_event("startup")
async def on_startup():
    # touch DB at startup to ensure connection is valid
    db = get_db()
    # optional: ping Mongo
    await db.command("ping")

@app.on_event("shutdown")
async def on_shutdown():
    return close_client()

@app.get("/health", tags=["system"])
async def health_check():
    return {"status": "ok"}

app.include_router(valuation_router, prefix="/valuations", tags=["valuations"])
