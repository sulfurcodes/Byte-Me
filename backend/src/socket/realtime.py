import socketio
from backend.src.models.config import settings
from src.controllers import room_controller

sio = socketio.AsyncServer(
    async_mode="asgi",
    cors_allowed_origins=[settings.ALLOWED_ORIGIN]
)

@sio.event
async def connect(sid, environ, auth=None):
    print(f"Connected: {sid}")

@sio.event
async def create_room(sid, data):
    await room_controller.create_room(sio, sid, data)

@sio.event
async def join_room(sid, data):
    await room_controller.join_room(sio, sid, data)

@sio.event
async def leave_room(sid, data):
    await room_controller.leave_room(sio, sid)

@sio.event
async def disconnect(sid, reason=None):
    print(f"Disconnected: {sid}")