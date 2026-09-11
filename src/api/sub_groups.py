from typing import Optional

from fastapi import APIRouter, Request
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.exceptions import HTTPException

from src.crud.subscriptions import get_user_subscriptions, add_subscription_to_db, get_user_subscription
from src.database import SessionDep
from src.schemas import SubscriptionAddModel, AddSubGroupModel
from src.services.auth import SecurityRequiredDep, get_user_id_from_token

router = APIRouter(
    prefix="/sub_groups",
    tags=["sub_groups"],
    dependencies=[SecurityRequiredDep]
)

@router.post("/")
async def add_sub_group(data: AddSubGroupModel):
