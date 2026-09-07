from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./hygitrust.db"

    class Config:
        env_file = "backend/.env"
        extra = "ignore"

settings = Settings()
