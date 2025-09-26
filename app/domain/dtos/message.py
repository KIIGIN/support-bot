from datetime import datetime

from pydantic import BaseModel

from app.domain.enums.roles import UserRole


class MessageBaseDTO(BaseModel):
    ticket_id: int
    sender_id: int
    sender_role: UserRole
    text: str


class MessageCreateDTO(MessageBaseDTO):
    pass


class MessageReadDTO(MessageBaseDTO):
    id: int
    created_at: datetime
    updated_at: datetime | None

    model_config = {"from_attributes": True}
