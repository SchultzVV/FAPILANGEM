from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    env: str = Field("dev", validation_alias="ENV")
    log_level: str = Field("INFO", validation_alias="LOG_LEVEL")

    gemini_api_key: str | None = Field(default=None, validation_alias="GEMINI_API_KEY")
    gemini_model: str = Field(default="gemini-1.5-pro-latest", validation_alias="GEMINI_MODEL")

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
