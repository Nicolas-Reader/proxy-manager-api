from typing import Optional

from fastapi import APIRouter, Request
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.exceptions import HTTPException

from src.crud.subscriptions import get_user_subscriptions, add_subscription_to_db, get_user_subscription
from src.database import SessionDep
from src.schemas import SubscriptionAddModel
from src.services.auth import SecurityRequiredDep, get_user_id_from_token

router = APIRouter(
    prefix="/subscriptions",
    tags=["subscriptions"],
    dependencies=[SecurityRequiredDep]
)

@router.post("/")
async def add_subscription(data: SubscriptionAddModel, session: SessionDep, request: Request):
    user_id = await get_user_id_from_token(request)

    await add_subscription_to_db(session, user_id, data)

    return {"ok": True}


@router.get("/")
async def all_user_subscriptions(session: SessionDep, request: Request, start: int = 0, limit: Optional[int] = None):
    user_id = await get_user_id_from_token(request)

    return await get_user_subscriptions(session, user_id, start, limit)


@router.get("/{sub_id}")
async def subscription_info(sub_id: int, session: SessionDep, request: Request):
    user_id = await get_user_id_from_token(request)

    sub = await get_user_subscription(session, sub_id)

    if not sub:
        raise HTTPException(status_code=404, detail="Subscription not found")
    if sub.user_id != user_id:
        raise HTTPException(status_code=403, detail="Access to this subscription denied")

    return sub

# Пока не надо
# @router.get("/<sub_id>/content")
# async def subscription_content(sub_id: int):
#     pass