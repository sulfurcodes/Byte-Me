from fastapi import FastAPI
api = FastAPI()

@api.get("/health")
def health():
    return {"status": "ok"}

# uv run uvicorn src.main:api --reload