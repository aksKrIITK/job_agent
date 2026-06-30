import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "JobAgent API"
    DATABASE_URL: str = "sqlite:///./jobagent.db"
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "your-openai-api-key")

    class Config:
        env_file = ".env"

settings = Settings()
