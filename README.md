# ByteMe()

> **Settle it in the editor.**

A silly little 1v1 multiplayer Python coding game where you and a friend have five minutes to solve the same problem while sabotaging each other along the way.

![Flutter Web](https://img.shields.io/badge/Flutter_Web-02569B?style=flat&logo=flutter&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![Socket.IO](https://img.shields.io/badge/Socket.IO-010101?style=flat&logo=socket.io&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat&logo=redis&logoColor=white)
![Pyodide](https://img.shields.io/badge/Pyodide-654FF0?style=flat&logo=webassembly&logoColor=white)

## How to Play

- Pick a nickname and an avatar, create a private room and invite a friend.
- Solve the same Python problem within five minutes.
- Write and execute Python directly in your browser.
- Earn and spend **Bytes** to sabotage your opponent.
- Pass all five test cases first to win. If time runs out, the highest score wins. Equal scores mean a draw.

## Abilities

| Ability | Cost | Effect |
|---------|------|--------|
| 🧊 Freeze | 35 Bytes | Disable your opponent's editor for 3 seconds |
| 🌫️ Fog | 25 Bytes | Blur their editor for 5 seconds |
| 🌋 Earthquake | 20 Bytes | Shake their editor for 5 seconds |
| 🛡️ Shield | 30 Bytes | Block the next incoming attack |
| 🪞 Reflect | 45 Bytes | Send the next attack back to your opponent |

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Flutter Web | Frontend & code editor |
| FastAPI | Backend |
| Socket.IO | Real-time multiplayer communication |
| Redis | Temporary room and game state |
| Pydantic | Data models and validation |
| Pyodide | Browser-side Python execution |
| uv | Python dependency management |

## Project Structure

    Byte-Me/
    ├── backend/
    │   ├── src/
    │   │   ├── controllers/
    │   │   │   └── roomcontrollers.py
    │   │   ├── models/
    │   │   │   ├── config.py
    │   │   │   ├── playermodel.py
    │   │   │   └── room.py
    │   │   ├── socket/
    │   │   │   └── realtime.py
    │   │   └── main.py
    │   ├── pyproject.toml
    │   └── uv.lock
    ├── frontend/
    └── README.md