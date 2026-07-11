from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Application
    app_name: str = "QAgent Platform"
    app_version: str = "1.0.0"
    app_env: str = "development"

    # Server
    host: str = "0.0.0.0"
    port: int = 8000

    # LLM (Optional for now)
    qwen_api_key: str = ""

    # PostgreSQL
    postgres_user: str
    postgres_password: str
    postgres_db: str
    postgres_host: str
    postgres_port: int

    database_url: str

    # Redis
    redis_host: str
    redis_port: int

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()
