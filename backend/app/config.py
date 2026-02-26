from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Secure File Server Manager"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = "CHANGEME_SECRET_KEY_FOR_PRODUCTION"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8  # 8 days
    DATABASE_URL: str = "sqlite:///./file_server.db"
    
    class Config:
        env_file = ".env"

settings = Settings()
