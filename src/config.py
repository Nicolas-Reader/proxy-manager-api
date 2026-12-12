from fastapi import Request

from pydantic_settings import BaseSettings, SettingsConfigDict

from redis.asyncio import Redis


_ENV_PATH = ".env" if __name__ != "__main__" else "../.env"


def get_redis(request: Request) -> Redis:
    return request.app.state.redis

class Settings(BaseSettings):
    AUTH_KEY: str

    DB_HOST: str
    DB_PORT: int

    DB_NAME: str

    DB_USER: str
    DB_PASS: str

    REDIS_HOST: str
    REDIS_PORT: int

    @property
    def DB_URL(self):
        return ("postgresql+asyncpg://{user}:{password}@{host}:{port}"
                .format(
                    user=self.DB_USER,
                    password=self.DB_PASS,
                    host=self.DB_HOST,
                    port=self.DB_PORT
        ))

    @property
    def REDIS_URL(self):
        return ("redis://{host}:{port}"
                .format(
                    host=settings.REDIS_HOST,
                    port=settings.REDIS_PORT,
                ))

    model_config = SettingsConfigDict(
        env_file=_ENV_PATH,
    )

settings = Settings()


