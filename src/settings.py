from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    LOG_LEVEL: str = "INFO"
    MODEL_PATH: Path = Path("./artifacts/ruBert-base/lora/model")
    TOKENIZER_PATH: Path = Path("./artifacts/ruBert-base/lora/tokenizer")
    REDIS_URL: str = "redis://localhost:6379/0"
    API_TITLE: str = "Review Classification API"
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8001
    REDIS_URL: str = "redis://localhost:6379/0"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()