from datetime import datetime

from pydantic import BaseModel, ConfigDict, HttpUrl


class LinkBase(BaseModel):
    long_url: HttpUrl


class LinkCreate(LinkBase):
    pass


class LinkResponse(LinkBase):
    id: int
    short_url: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
