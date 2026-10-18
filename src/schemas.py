from typing import Optional, Any

from pydantic import BaseModel, Field, HttpUrl, ConfigDict


class UserAddModel(BaseModel):
    username: str
    password: str

class SubscriptionAddModel(BaseModel):
    name: str
    url: HttpUrl

    device_headers: Optional[dict] = Field(
        description="Generates, if not implemented. PS: See in chapter 'Headers' how to get them."
    )

class AddSubGroupModel(BaseModel):
    included_sub_ids: list[int]

class SubscriptionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int

    name: str
    url: HttpUrl

    device_headers: dict[str, Any]

class SubGroupResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int

    public_id: str

    subscriptions: list[SubscriptionResponse]
