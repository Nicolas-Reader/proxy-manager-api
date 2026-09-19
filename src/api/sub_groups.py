from fastapi import APIRouter, HTTPException

from src.crud.sub_groups import add_sub_group, get_sub_group
from src.crud.subscriptions import change_sub_group, get_subscriptions_by_group
from src.schemas import AddSubGroupModel
from src.depends import SessionDep, SecurityRequiredDep, UserIdDep

router = APIRouter(
    prefix="/sub_groups",
    tags=["sub_groups"],
    dependencies=[SecurityRequiredDep]
)

@router.post("/")
async def create_sub_group(session: SessionDep, data: AddSubGroupModel, user_id: UserIdDep):
    sub_group = await add_sub_group(session)

    for sub_id in data.included_sub_ids:
        await change_sub_group(session, user_id, sub_id, sub_group.id)

    return {"ok": True}

@router.get("/")
async def get_user_sub_group(session: SessionDep, user_id: UserIdDep):
    sub_group = await get_sub_group(session, user_id=user_id)

    if sub_group is None:
        raise HTTPException(status_code=404, detail="Subscription group not found")

    subscriptions = await get_subscriptions_by_group(session, sub_group.id)

    return {
        "id": sub_group.id,
        "public_id": sub_group.public_id,
        "subscriptions": subscriptions
    }



