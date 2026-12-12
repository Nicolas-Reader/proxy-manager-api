from typing import Annotated
from fastapi import Depends
from httpx import AsyncClient

from redis import Redis
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Request

from src.config import get_redis
from src.database import get_session
from src.services.auth import security, get_user_id_from_token
from src.utils.rate_limiter import check_rate_limit

SecurityRequiredDep = Depends(security.access_token_required)
UserIdDep = Annotated[int, Depends(get_user_id_from_token)]

SessionDep = Annotated[AsyncSession, Depends(get_session)]
RedisDep = Annotated[Redis, Depends(get_redis)]

def get_http_client(request: Request) -> AsyncClient:
    return request.app.state.http_client

HTTPClientDep = Annotated[AsyncClient, Depends(get_http_client)]


def RateLimit(limit: int, window: int, is_general_limit: bool = False, with_user_id: bool = True):
    """
    Dependency for limit rates with Redis.
    :param limit: Request Count
    :param window: Time when the limit expires (in seconds)
    :param is_general_limit: Specifies whether the limit will be specialized by URL path
    """
    async def dependency(req: Request, redis: RedisDep, user_id: UserIdDep):
        key = f"rate_limit:{user_id}:{req.url.path}" if not is_general_limit else f"rate_limit:{user_id}"

        await check_rate_limit(
            redis, key,
            limit, window
        )

    async def alter_dependency(req: Request, redis: RedisDep):
        key = f"rate_limit:{req.url.path}"

        await check_rate_limit(
            redis, key,
            limit, window
            )

    return Depends(dependency) if with_user_id else Depends(alter_dependency)