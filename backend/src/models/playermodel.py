from pydantic import BaseModel

class Player(BaseModel):
    player_id: str
    sid: str
    nickname: str
    avatar_id: str
    is_host: bool = False
    is_ready: bool = False
    score: int = 0
    bytes_balance: int = 30