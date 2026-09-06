from typing import Optional

from sqlalchemy import select, delete, insert, update

from src.database import SessionDep
from src.models import SubscriptionsOrm
from src.schemas import SubscriptionAddModel
from src.utils.fake_device_headers import DeviceHeaders


async def add_subscription_to_db(session: SessionDep, user_id: int, sub_data: SubscriptionAddModel):
    if sub_data.device_headers is None:
        device_h = DeviceHeaders.from_random_data()
        sub_data.device_headers = device_h.generate()

    sub = SubscriptionsOrm(
        user_id=user_id, name=sub_data.name,
        url=sub_data.url, device_headers=sub_data.device_headers
    )

    session.add(sub)

    await session.commit()


async def get_user_subscriptions(session: SessionDep, user_id: int, start: int, limit: Optional[int]) -> list[dict]:
    stmt = (
        select(SubscriptionsOrm)
            .filter_by(user_id=user_id)
            .offset(start)
            .limit(limit)
    )
    result = await session.execute(stmt)

    return result.scalars().all()


async def get_user_subscription(session: SessionDep, sub_id: int,) -> SubscriptionsOrm:
    return await session.get(SubscriptionsOrm, sub_id)