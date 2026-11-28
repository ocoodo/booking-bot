from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    bot_token: str
    db_url: str

    work_start: int
    work_end: int
    book_days: int = 30

    model_config = SettingsConfigDict(env_file='.env')


settings = Settings()
