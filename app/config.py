import os
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseModel):
    APP_NAME: str = "Movie Management API"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./movies.db")

settings = Settings()
