from typing import Optional

from sqlalchemy import select, delete, insert, update
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import SubscriptionsOrm
from src.schemas import SubscriptionAddModel
from src.utils.fake_device_headers import DeviceHeaders


async def add_subscription_to_db(session: AsyncSession, user_id: int, sub_data: SubscriptionAddModel):
    if sub_data.device_headers is None:
        device_h = DeviceHeaders.from_random_data()
        sub_data.device_headers = device_h.generate()

    sub = SubscriptionsOrm(
        user_id=user_id, name=sub_data.name,
        url=str(sub_data.url), device_headers=sub_data.device_headers
    )

    session.add(sub)

    await session.commit()


async def get_user_subscriptions(session: AsyncSession, user_id: int, start: int, limit: Optional[int] = None) -> list[SubscriptionsOrm]:
    stmt = (
        select(SubscriptionsOrm)
            .filter_by(user_id=user_id)
            .offset(start)
            .limit(limit)
    )
    result = await session.scalars(stmt)

    return result.all()


async def _get_subscriptions_by_ids(session: AsyncSession, sub_ids: list[int] | int, user_id: int = None):
    if isinstance(sub_ids, int):
        sub_ids = [sub_ids]

    stmt = select(SubscriptionsOrm).where(
        SubscriptionsOrm.id.in_(sub_ids),
        (SubscriptionsOrm.user_id == user_id) if user_id else None
    )

    result = await session.scalars(stmt)

    return result.all()


async def get_user_subscription(session: AsyncSession, sub_id: int) -> SubscriptionsOrm | None:
    return await session.get(SubscriptionsOrm, sub_id)
