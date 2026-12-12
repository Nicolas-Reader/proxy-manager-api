from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI
from redis.asyncio import Redis, ConnectionPool

from src.api import get_routers
from src.config import settings


# from src.database import drop_tables, init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    pool = ConnectionPool.from_url(
        settings.REDIS_URL,
        max_connections=10,
        decode_responses=True
    )
    http_client = httpx.AsyncClient(
        timeout=30.0,
        follow_redirects=True
    )

    app.state.http_client = http_client
    app.state.redis = Redis(connection_pool=pool)

    yield

    await app.state.redis.close()
    await app.state.http_client.aclose()

    await pool.disconnect()


app = FastAPI(lifespan=lifespan)

for router in get_routers():
    app.include_router(router)

# asyncio.create_task(drop_tables())
# asyncio.create_task(init_db())
