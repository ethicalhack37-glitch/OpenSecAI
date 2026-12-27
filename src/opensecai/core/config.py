import os
from dataclasses import dataclass


def get_bool(value: str) -> bool:
    value = value.strip().lower()

    if value in ("true", "1", "yes", "on"):
        return True

    if value in ("false", "0", "no", "off"):
        return False

    raise ValueError(f"Invalid boolean value: {value}")


def get_port(value: str) -> int:
    try:
        port = int(value)
    except ValueError:
        raise ValueError(
            f"Invalid API_PORT: '{value}'. Port must be an integer."
        ) from None

    if not 1 <= port <= 65535:
        raise ValueError(
            f"Invalid API_PORT: {port}. Port must be between 1 and 65535."
        )

    return port


@dataclass(frozen=True)
class Settings:
    APP_NAME: str = os.getenv("APP_NAME", "OpenSecAI")
    APP_VERSION: str = os.getenv("APP_VERSION", "0.1.0")
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    API_HOST: str = os.getenv("API_HOST", "127.0.0.1")
    API_PORT: int = get_port(os.getenv("API_PORT", "8000"))
    DEBUG: bool = get_bool(os.getenv("DEBUG", "true"))


settings = Settings()
