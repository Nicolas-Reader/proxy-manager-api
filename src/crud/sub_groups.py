import nanoid

from sqlalchemy import select, delete, insert, update
from sqlalchemy.ext.asyncio import AsyncSession

from src.crud.subscriptions import _get_subscriptions_by_ids
from src.models import SubGroupsOrm


async def add_sub_group(session: AsyncSession, user_id: int) -> SubGroupsOrm:
    sub_group = SubGroupsOrm(
        public_id=nanoid.generate(),
        user_id=user_id
    )

    session.add(sub_group)

    await session.commit()
    await session.refresh(sub_group)

    return sub_group

async def get_sub_groups(session: AsyncSession, **filters) -> list[SubGroupsOrm]:
    """
    :param session: SqlAlchemy Session
    :param filters: filter by `user_id`, `id` or `public_id`
    :return: List of Group Models
    """

    stmt = select(SubGroupsOrm).filter_by(**filters)

    result = await session.scalars(stmt)
    sub_groups = result.all()

    return sub_groups


async def add_subs_to_group(session: AsyncSession, user_id: int, sub_group: SubGroupsOrm, sub_ids: list[int] | int):
    subs_info = await _get_subscriptions_by_ids(session, sub_ids, user_id=user_id)

    for sub_info in subs_info:
        sub_group.subscriptions.append(sub_info)

    await session.commit()


async def remove_subs_from_group(session: AsyncSession, user_id: int, sub_group: SubGroupsOrm, sub_ids: list[int] | int):
    subs_info = await _get_subscriptions_by_ids(session, sub_ids, user_id=user_id)

    for sub_info in subs_info:
        sub_group.subscriptions.remove(sub_info)

    await session.commit()

