import socketio
from src.config import settings

sio = socketio.AsyncServer(
    async_mode="asgi",
    cors_allowed_origins=[settings.ALLOWED_ORIGIN]
)

@sio.event
async def connect(sid, environ, auth=None):
    print(f"Connected: {sid}")

@sio.event
async def disconnect(sid, reason=None):
    print(f"Disconnected: {sid}")

@sio.event
async def hello(sid, data):
    await sio.emit("hello_back",{"message": f"Hello {data['nickname']}"},to=sid)