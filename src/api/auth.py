from fastapi import APIRouter, Response, HTTPException, status

from src.crud.users import add_user_to_db, check_user
from src.database import SessionDep
from src.schemas import UserAddModel
from src.services.auth import create_access_token

router = APIRouter(
    prefix="/auth",
    tags=["auth"])


@router.post("/register")
async def register(data: UserAddModel, session: SessionDep, response: Response):
    user = await add_user_to_db(session, data)

    token_name, token = create_access_token(user.id)
    response.set_cookie(token_name, token)

    return {"ok": True}


@router.post("/login")
async def login(data: UserAddModel, session: SessionDep, response: Response):
    user_or_none = await check_user(session, user=data)

    if user_or_none is None:
        raise HTTPException(
            status_code=401,
            detail="username or password incorrect"
        )

    token_name, token = create_access_token(user_or_none.id)
    response.set_cookie(token_name, token)

    return {"ok": True}