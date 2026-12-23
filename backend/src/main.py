import socketio
import redis.asyncio as redis
from fastapi import FastAPI, HTTPException
from redis.exceptions import RedisError
from src.config import settings
from src.realtime import sio

api = FastAPI(title="ByteMe", description="Settle it in the editor.", version="0.1.0")

async def startup():
    api.state.redis = redis.from_url(
        settings.REDIS_URL,
        decode_responses=True,
        socket_connect_timeout=2,
        socket_timeout=2,
    )

async def shutdown():
    await api.state.redis.aclose()

@api.get("/health")
async def health():
    try:
        await api.state.redis.ping()
        return {"status": "ok", "redis": "connected"}
    except RedisError:
        raise HTTPException(status_code=503, detail="Redis unavailable")

app = socketio.ASGIApp(
    sio, other_asgi_app=api, on_startup=startup, on_shutdown=shutdown
)

# uv run uvicorn src.main:app --reload
