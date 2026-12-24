from pydantic import BaseModel
from src.models.playermodel import Player

class Room(BaseModel):
    room_code: str
    status: str = "WAITING"
    players: list[Player] 