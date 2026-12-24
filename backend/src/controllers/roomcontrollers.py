import asyncio
import secrets
from pydantic import ValidationError
from src.models.playermodel import Player
from src.models.room import Room

lock = asyncio.Lock()
TTL = 900

def roomIdGenerator():
    return "".join(
        secrets.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789") for _ in range(6)
    )

async def save_room(db, room):
    pipe = db.pipeline()
    pipe.set(f"room:{room.room_code}", room.model_dump_json(), ex=TTL)
    for player in room.players:
        pipe.set(f"sid:{player.sid}", room.room_code, ex=TTL)
    await pipe.execute()

async def error(sio, sid, message):
    await sio.emit("game_error", {"message": message}, to=sid)

async def create_room(sio, db, sid, data):
    try:
        async with lock:
            if await db.exists(f"sid:{sid}"):
                return await error(sio, sid, "Already in a room")
            code = roomIdGenerator()
            while await db.exists(f"room:{code}"):
                code = roomIdGenerator()
            player = Player(
                sid=sid,
                nickname=data["nickname"].strip(),
                avatar_id=data["avatar_id"],
                is_host=True,
            )
            room = Room(room_code=code, players=[player])
            await sio.close_room(code)
            await sio.enter_room(sid, code)
            await save_room(db, room)
        await sio.emit(
            "room_created", {"room_code": code, "player": player.public()}, to=sid
        )
        await sio.emit("room_updated", room.public(), to=code)
    except (ValidationError, KeyError, TypeError, AttributeError):
        await error(sio, sid, "Invalid player details")

async def join_room(sio, db, sid, data):
    try:
        async with lock:
            if await db.exists(f"sid:{sid}"):
                return await error(sio, sid, "Already in a room")
            code = data["room_code"].strip().upper()
            raw = await db.get(f"room:{code}")
            if not raw:
                return await error(sio, sid, "Room not found")
            room = Room.model_validate_json(raw)
            if len(room.players) >= 2:
                return await error(sio, sid, "Room is full")
            if room.status != "WAITING":
                return await error(sio, sid, "Game already started")
            player = Player(
                sid=sid, nickname=data["nickname"].strip(), avatar_id=data["avatar_id"]
            )
            if player.nickname.lower() == room.players[0].nickname.lower():
                return await error(sio, sid, "Nickname already taken")
            room.players.append(player)
            room.status = "READY"
            await sio.enter_room(sid, code)
            await save_room(db, room)
        await sio.emit(
            "room_joined", {"room_code": code, "player": player.public()}, to=sid
        )
        await sio.emit("room_updated", room.public(), to=code)
    except (ValidationError, KeyError, TypeError, AttributeError):
        await error(sio, sid, "Invalid room or player details")

async def leave_room(sio, db, sid, disconnected=False):
    async with lock:
        code = await db.get(f"sid:{sid}")
        if not code:
            return
        raw = await db.get(f"room:{code}")
        await db.delete(f"sid:{sid}")
        if not disconnected:
            await sio.leave_room(sid, code)
            await sio.emit("room_left", {}, to=sid)
        if not raw:
            return
        room = Room.model_validate_json(raw)
        room.players = [p for p in room.players if p.sid != sid]
        if not room.players:
            await db.delete(f"room:{code}")
            return
        room.players[0].is_host = True
        room.players[0].is_ready = False
        room.status = "WAITING"
        await save_room(db, room)
    await sio.emit("room_updated", room.public(), to=code)
