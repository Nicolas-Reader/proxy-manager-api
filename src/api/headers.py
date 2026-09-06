from typing import Optional, Annotated

from fastapi import APIRouter, Request, Header
from redis.asyncio import Redis

from src.database import RedisDep

router = APIRouter(
    prefix="/headers",
    tags=["headers"],
)

GET_APP_HEADERS_TEXT = ("User can add this url like sub in Happ and backend automatically get his headers.\n" +
                        "PS: Headers stores in app for 10 minutes")


@router.get("/app", description=GET_APP_HEADERS_TEXT)
async def app_headers_checker(user_id: int, request: Request, redis: RedisDep, user_agent: Annotated[Optional[str], Header()] = None):
    if not user_agent or "happ" not in user_agent.lower():
        return {
            "ok": False,
            "comment": "Use this link in happ to get your headers"
        }
    await redis.hsetex(
        name=f"headers:{user_id}",
        mapping=request.headers,
        ex=60 * 10 # 10 minute ttl
    )

    info_configs = []
    for text in ["👋 Увидели ваши заголовки", "📦 Заголовки успешно сохранены ✅", "🎉 Можете переходить обратно на сайт ↩️"]:
        info_configs.append({
          "remarks": text,
          "inbounds": [],
          "outbounds": []
        })

    return info_configs


@router.get("/get/<user_id>", description="Using this url you can get headers from db.")
async def get_user_headers(user_id: int, redis: RedisDep):
    headers = await redis.hgetall(f"headers:{user_id}")

    if not headers:
        return {
            "ok": False,
            "content": None,
            "comment": "Headers expired or not exists"
        }

    return headers





