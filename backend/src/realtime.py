import socketio
from main import api

sio = socketio.AsyncServer(async_mode='asgi')
sio.attach(api)

@sio.event
async def connect(sid, environ):
    sio.connect('http://localhost:8000')
    print(f"Client connected: {sid}")