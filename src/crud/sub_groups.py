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

async def get_id_by_public_id(session: AsyncSession, public_id: str) -> int | None:
    stmt = select(SubGroupsOrm).filter_by(public_id=public_id)

    result = await session.execute(stmt)
    sub_group = result.one_or_none()

    return sub_group[0] if sub_group else None
