from pydantic_settings import BaseSettings

class Config(BaseSettings):
    DATABASE_URL: str

    OPEN_ROUTER_KEY: str
    OPEN_ROUTER_MODEL: str
    OPEN_ROUTER_BASE_URL: str = "https://openrouter.ai/api/v1"

    SMTP_HOST: str
    SMTP_PORT: int
    SMTP_USER: str
    SMTP_PASSWORD: str
    SMTP_FROM: str

    GOOGLE_CALENDAR_ID: str | None = None
    GOOGLE_SERVICE_ACCOUNT_FILE: str | None = None

    WAHA_BASE_URL: str
    WAHA_SESSION: str = "default"
    WAHA_API_KEY: str | None = None

    class Config:
        env_file = ".env"

config = Config()