import logging

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import HttpUrl, SecretStr

# Set up basic logging configurations
logging.basicConfig(
    filename="mcp_server.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


class Settings(BaseSettings):
    # This tells the Settings to read from the .env file
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )

    # These environment variables will be automatically read and validated with the type annotation
    POKE_API: HttpUrl
    POKE_PAT: SecretStr


settings = Settings()
