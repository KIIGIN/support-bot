from datetime import datetime

from pydantic import BaseModel

from app.domain.enums.statuses import SupportStatus
from app.infrastructure.formatters import time


class SupportBaseDTO(BaseModel):
    tg_id: int
    name: str
    status: SupportStatus


class SupportCreateDTO(SupportBaseDTO):
    status: SupportStatus = SupportStatus.FREE


class SupportReadDTO(SupportBaseDTO):
    id: int
    created_at: datetime
    updated_at: datetime | None

    model_config = {"from_attributes": True}


class SupportPreviewDTO(BaseModel):
    name: str
    tg_id: int
    updated_at: str

    @classmethod
    def from_model(cls, support: SupportReadDTO) -> "SupportPreviewDTO":
        return cls(
            name=support.name,
            tg_id=support.tg_id,
            updated_at=time.format_dt(support.updated_at)
            if support.updated_at else "-",
        )


class SupportUpdateDTO(BaseModel):
    name: str | None = None
    status: SupportStatus | None = None
