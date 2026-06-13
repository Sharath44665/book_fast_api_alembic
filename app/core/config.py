from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "mysql+aiomysql://sharath:localdb%4044665@localhost:3306/fastapidb"
    PROJECT_NAME: str = "Book api demo 2"
    # API_V1_STR: str = "/api/v1"

    class Config:
        env_file = ".env"


settings = Settings()