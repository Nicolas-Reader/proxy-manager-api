from fastapi import APIRouter, HTTPException

from src.crud.sub_groups import add_sub_group, get_sub_groups, add_subs_to_group, remove_subs_from_group
from src.models.schemas import AddSubGroupModel, SubGroupResponse
from src.depends import SessionDep, SecurityRequiredDep, UserIdDep

router = APIRouter(
    prefix="/sub_groups",
    tags=["sub_groups"],
    dependencies=[SecurityRequiredDep]
)

@router.post("/")
async def create_sub_group(session: SessionDep, data: AddSubGroupModel, user_id: UserIdDep):
    sub_group = await add_sub_group(session, user_id)

    await add_subs_to_group(session, user_id, sub_group, data.included_sub_ids)

    return {
        "public_id": sub_group.public_id,
        "ok": True
    }


@router.get("/", response_model=list[SubGroupResponse])
async def get_user_sub_groups(session: SessionDep, user_id: UserIdDep):
    return await get_sub_groups(session, user_id=user_id)


@router.post("/{public_id}/subscriptions")
async def add_sub_to_group(session: SessionDep, public_id: str, sub_id: int, user_id: UserIdDep):
    sub_groups = await get_sub_groups(session, public_id=public_id)

    if len(sub_groups) <= 0: raise HTTPException(
        status_code=404,
        detail="Subscription group not found"
    )

    await add_subs_to_group(session, user_id, sub_groups[0], sub_id)

    return {"ok": True}


@router.delete("/{public_id}/subscriptions/{sub_id}")
async def remove_sub_from_group(session: SessionDep, public_id: str, sub_id: int, user_id: UserIdDep):
    sub_groups = await get_sub_groups(session, public_id=public_id)

    if not sub_groups: raise HTTPException(
        status_code=404,
        detail="Subscription group not found"
    )

    await remove_subs_from_group(session, user_id, sub_groups[0], sub_id)

    return {"ok": True}

