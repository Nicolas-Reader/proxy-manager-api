from fastapi import APIRouter

from src.services.auth import SecurityRequiredDep

router = APIRouter(
    prefix="/users",
    tags=["users"],
    dependencies=[SecurityRequiredDep]
)

@router.get("/<username>")
async def user_profile():
    pass                # Б** честно пока хз что можно написать в профиль, поэтому пойду писать подписки :-)