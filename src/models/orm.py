from typing import Annotated, Dict, Any

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy.dialects.postgresql import JSONB

from src.database import Base


int_pkey = Annotated[int, mapped_column(primary_key=True)]


class UsersOrm(Base):
    __tablename__ = "users"

    id: Mapped[int_pkey]

    username: Mapped[str] = mapped_column(String(32), unique=True)
    password_hash: Mapped[str]


class SubscriptionsOrm(Base):
    __tablename__ = "subscriptions"

    id: Mapped[int_pkey]

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))

    name: Mapped[str] = mapped_column(String(256))
    url: Mapped[str]

    device_headers: Mapped[Dict[str, Any]] = mapped_column(JSONB)


class SubGroupsOrm(Base):
    __tablename__ = "sub_groups"

    id: Mapped[int_pkey]
    public_id: Mapped[str] = mapped_column(String(21), unique=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))

    subscriptions: Mapped[list[SubscriptionsOrm]] = relationship(
        secondary="subscriptions_groups",
        lazy="selectin",
    )


class SubscriptionsGroupOrm(Base):
    __tablename__ = "subscriptions_groups"

    subscription_id: Mapped[int] = mapped_column(
        ForeignKey("subscriptions.id", ondelete="CASCADE"),
        primary_key=True,
    )

    group_id: Mapped[int] = mapped_column(
        ForeignKey("sub_groups.id", ondelete="CASCADE"),
        primary_key=True,
    )
