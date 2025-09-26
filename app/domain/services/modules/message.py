from app.domain.dtos.message import MessageCreateDTO, MessageReadDTO
from app.infrastructure.database.models import Message
from app.infrastructure.database.repositories import MessageRepository


class MessageService:
    def __init__(self, msg_repo: MessageRepository):
        self._msg_repo = msg_repo

    async def add(self, dto: MessageCreateDTO) -> MessageReadDTO:
        model = await self._msg_repo.add(Message(**dto.model_dump()))
        return MessageReadDTO.model_validate(model)

    async def get_by_id(self, message_id: int) -> MessageReadDTO | None:
        model = await self._msg_repo.get_by_id(message_id)
        return MessageReadDTO.model_validate(model) if model else None

    async def list_by_ticket_id(self, ticket_id: int) -> list[MessageReadDTO]:
        models = await self._msg_repo.get_all(Message.ticket_id == ticket_id)
        return [MessageReadDTO.model_validate(mdl) for mdl in models]

    async def delete_by_ticket_id(self, ticket_id: int) -> int:
        count = await self._msg_repo.delete_by_filters(Message.ticket_id == ticket_id)
        return count  # type: ignore
