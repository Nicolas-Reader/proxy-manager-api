import nanoid

from sqlalchemy import select, delete, insert, update
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import SubGroupsOrm


async def add_sub_group(session: AsyncSession) -> SubGroupsOrm:
    sub_group = SubGroupsOrm(
        public_id=nanoid.generate(),
    )

    session.add(sub_group)

    await session.commit()
    await session.refresh(sub_group)

    return sub_group

async def get_sub_group(session: AsyncSession, **filters) -> SubGroupsOrm | None:
    """
    :param session: SqlAlchemy Session
    :param filters: user_id or public_id
    :return: Group Model or None
    """

    stmt = select(SubGroupsOrm).filter_by(**filters)

    result = await session.execute(stmt)
    sub_group = result.scalar_one_or_none()

    return sub_group

