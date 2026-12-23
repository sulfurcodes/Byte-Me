from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    REDIS_URL: str = "redis://127.0.0.1:6379/0"
    ALLOWED_ORIGIN: str = "http://localhost:5173"
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
