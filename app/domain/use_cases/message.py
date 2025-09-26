from app.domain.dtos.message import MessageReadDTO, MessageCreateDTO
from app.domain.services import Services
from app.domain.use_cases.user import get_user_role


async def add_message(
    services: Services,
    ticket_id: int,
    telegram_id: int,
    text: str,
) -> MessageReadDTO:
    sender_role = await get_user_role(services, telegram_id)
    dto = MessageCreateDTO(
        ticket_id=ticket_id,
        sender_id=telegram_id,
        sender_role=sender_role,
        text=text,
    )
    return await services.messages.add(dto)
