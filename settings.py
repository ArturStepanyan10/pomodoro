


from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL

class DBSettings(BaseModel):
    DB_HOST: str = "localhost"
    DB_PORT: int = 5435
    DB_USER: str
    DB_PASSWORD: str
    DB_NAME: str

    @property
    def DATABASE_URL(self) -> URL:
        return URL.create(
            drivername="postgresql+asyncpg",
            username=self.DB_USER,
            password=self.DB_PASSWORD,
            host=self.DB_HOST,
            port=self.DB_PORT,
            database=self.DB_NAME,
        )


class Settings(BaseSettings):
    debug: bool = False
    
    db: DBSettings

    model_config = SettingsConfigDict(
        env_file=".env",
        env_nested_delimiter="__",
    )
    

settings = Settings()