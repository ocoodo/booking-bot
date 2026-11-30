from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    bot_token: str
    db_url: str
    admin_id: int

    timezone: str = "Europe/Moscow"
    work_start: int = 9
    work_end: int = 18
    book_days: int = 30

    model_config = SettingsConfigDict(env_file='.env')


settings = Settings()
