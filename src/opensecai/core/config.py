
import os
from dataclasses import dataclass

from dotenv import load_dotenv


PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../..")
)

ENV_FILE = os.path.join(PROJECT_ROOT, ".env")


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
    APP_NAME: str = "OpenSecAI"
    APP_VERSION: str = "0.1.0"
    ENVIRONMENT: str = "development"
    API_HOST: str = "127.0.0.1"
    API_PORT: int = 8000
    DEBUG: bool = True


def load_settings(env_file: str = ENV_FILE) -> Settings:
    load_dotenv(env_file, override=False)

    return Settings(
        APP_NAME=os.getenv("APP_NAME", "OpenSecAI"),
        APP_VERSION=os.getenv("APP_VERSION", "0.1.0"),
        ENVIRONMENT=os.getenv("ENVIRONMENT", "development"),
        API_HOST=os.getenv("API_HOST", "127.0.0.1"),
        API_PORT=get_port(os.getenv("API_PORT", "8000")),
        DEBUG=get_bool(os.getenv("DEBUG", "true")),
    )


settings = load_settings()
