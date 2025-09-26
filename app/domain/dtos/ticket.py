from datetime import datetime

from pydantic import BaseModel

from app.domain.dtos.message import MessageReadDTO
from app.domain.enums.statuses import TicketStatus
from app.infrastructure.formatters import time


class TicketBaseDTO(BaseModel):
    user_id: int
    operator_tg_id: int | None
    status: TicketStatus


class TicketCreateDTO(TicketBaseDTO):
    pass


class TicketReadDTO(TicketBaseDTO):
    id: int

    created_at: datetime
    updated_at: datetime | None

    model_config = {"from_attributes": True}


class TicketWithMessagesDTO(TicketReadDTO):
    messages: list[MessageReadDTO] = []


class TicketPreviewDTO(BaseModel):
    id: int
    preview: str
    created_at: str

    @classmethod
    def from_model(cls, ticket: TicketWithMessagesDTO) -> "TicketPreviewDTO":
        msg_text = ticket.messages[0].text if ticket.messages else "Пусто"
        preview = cls._shorten(msg_text, max_len=20)

        return cls(
            id=ticket.id,
            preview=preview,
            created_at=time.format_dt(ticket.created_at),
        )

    @staticmethod
    def _shorten(text: str, max_len: int = 20) -> str:
        return text if len(text) <= max_len else text[:max_len] + "..."


class TicketUpdateDTO(BaseModel):
    operator_tg_id: int | None = None
    status: TicketStatus | None = None
