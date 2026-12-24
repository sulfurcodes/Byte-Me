import random

async def playerIdGenerator():
    characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    playerId = ""
    length = 6
    while length > 0:
        playerId += characters[random.randint(0, 61)]
        length -= 1
    return playerId