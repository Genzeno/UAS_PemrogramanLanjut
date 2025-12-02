from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "File Summarizer API"
    APP_VERSION: str = "1.0.0"
    ALLOWED_ORIGINS: list = ["*"]
    DEFAULT_RATIO: float = 0.2
    MAX_FILE_SIZE: int = 10 * 1024 * 1024  # 10MB

    class Config:
        env_file = ".env"

settings = Settings()