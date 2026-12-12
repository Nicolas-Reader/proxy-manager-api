from fastapi import APIRouter

from src.api.sub_groups import get_user_sub_groups
from src.crud.subscriptions import get_user_subscriptions
from src.depends import SecurityRequiredDep, UserIdDep, SessionDep
from src.models.orm import UsersOrm

router = APIRouter(
    prefix="/users",
    tags=["users"],
    dependencies=[SecurityRequiredDep]
)

@router.get("/me")
async def user_profile(session: SessionDep, user_id: UserIdDep):
    user = await session.get(UsersOrm, user_id)

    user_subs = await get_user_subscriptions(session, user_id, 0)
    user_sub_groups = await get_user_sub_groups(session, user_id)

    return {
        "user_id": user.id,
        "username": user.username,
        "statistics": {
            "subs_count": len(user_subs),
            "groups_count": len(user_sub_groups)
        }
    }