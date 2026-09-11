from sqlalchemy import select, delete, insert, update
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import SessionDep
from src.models import UsersOrm
from src.schemas import UserAddModel
from src.services.auth import hash_password, verify_password


async def add_user_to_db(session: AsyncSession, user: UserAddModel) -> UsersOrm:
    hashed_pwd = hash_password(user.password)

    user = UsersOrm(
        username=user.username,
        password_hash=hashed_pwd
    )

    session.add(user)

    await session.commit()
    await session.refresh(user)

    return user


async def check_user(session: AsyncSession, user: UserAddModel) -> UsersOrm | None:
    stmt = select(UsersOrm).filter_by(username=user.username)
    result = await session.execute(stmt)

    db_user = result.one_or_none()

    print(db_user)
    if db_user and verify_password(user.password, db_user[0].password_hash):
        return db_user[0]
    return None

