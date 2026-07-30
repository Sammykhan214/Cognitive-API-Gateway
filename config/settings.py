import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    # Gateway
    GATEWAY_HOST: str = "0.0.0.0"
    GATEWAY_PORT: int = 8000

    # Redis
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379")

    # ML / Anomaly
    ANOMALY_Z_THRESHOLD: float = 2.5
    PENALTY_MULTIPLIER: float = 0.5
    ADAPTIVE_WINDOW_SIZE: int = 100  # Number of recent payloads to consider for stats

settings = Settings()