import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI
from redis.asyncio import Redis, ConnectionPool

from src.api import get_routers
# from src.database import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    #1 Создаем пул соединений при старте приложения
    pool = ConnectionPool.from_url(
        "redis://localhost:6379",
        max_connections=10,
        decode_responses=True  # Автоматически декодирует bytes в str
    )

    app.state.redis = Redis(connection_pool=pool)

    print("🚀 Подключение к Redis установлено")
    yield

    # Закрываем пул соединений при остановке приложения
    await app.state.redis.close()
    await pool.disconnect()
    print("🛑 Подключение к Redis закрыто")

app = FastAPI(lifespan=lifespan)

for router in get_routers():
    app.include_router(router)

# asyncio.create_task(init_db())
