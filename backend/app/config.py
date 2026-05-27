import os
from pydantic_settings import BaseSettings, SettingsConfigDict

# Get the directory of the current file to resolve paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class Settings(BaseSettings):
    PROJECT_NAME: str = "WhatsApp Quiz Platform API"
    DEBUG: bool = True
    PORT: int = 8000
    HOST: str = "0.0.0.0"
    
    # MongoDB URL configuration
    MONGODB_URL: str = "mongodb://localhost:27017/quiz_platform"
    DATABASE_NAME: str = "quiz_platform"

    model_config = SettingsConfigDict(
        env_file=os.path.join(BASE_DIR, ".env"),
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()
