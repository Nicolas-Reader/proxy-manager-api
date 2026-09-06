import asyncio

from fastapi import FastAPI

from src.api import get_routers
from src.database import init_db

app = FastAPI()

for router in get_routers():
    app.include_router(router)

# asyncio.create_task(init_db())
