from typing import Annotated
from fastapi import Depends
from httpx import AsyncClient

from redis import Redis
from sqlalchemy.ext.asyncio import AsyncSession

from src.config import get_redis
from src.database import get_session
from src.services.auth import security, get_user_id_from_token

SecurityRequiredDep = Depends(security.access_token_required)
UserIdDep = Annotated[int, Depends(get_user_id_from_token)]

SessionDep = Annotated[AsyncSession, Depends(get_session)]
RedisDep = Annotated[Redis, Depends(get_redis)]

HTTPClientDep = Annotated[AsyncClient, Depends(lambda r: r.app.state.http_client)]
