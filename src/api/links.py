from fastapi import APIRouter, HTTPException

from src.crud.sub_groups import get_sub_groups
from src.depends import SessionDep, HTTPClientDep, RateLimit
from src.utils.subs_reader import SubsReader

router = APIRouter(
    prefix="/links",
    tags=["links"],
)

@router.get("/{public_id}",
            dependencies=[RateLimit(limit=4, window=60, with_user_id=False)])
async def get_sub_group_content(session: SessionDep, http_client: HTTPClientDep, public_id: str):
    sub_groups = await get_sub_groups(session, public_id=public_id)

    if len(sub_groups) <= 0: raise HTTPException(
        status_code=404,
        detail="Subscription group not found"
    )

    return await SubsReader.get_sub_content(http_client, sub_groups[0].subscriptions)
