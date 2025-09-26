from typing import Annotated

from pydantic import BaseModel, field_validator
from pydantic_settings import NoDecode


class BotSettings(BaseModel):
    token: str
    admin_ids: Annotated[list[int], NoDecode]

    @field_validator("admin_ids", mode="before")
    @classmethod
    def decode_numbers(cls, v: str) -> list[int]:
        return [int(x) for x in v.split(',')]
