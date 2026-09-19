from typing import Optional

from pydantic import BaseModel, Field, HttpUrl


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
