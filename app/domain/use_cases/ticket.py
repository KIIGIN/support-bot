from app.domain.dtos.support import SupportReadDTO, SupportUpdateDTO
from app.domain.dtos.ticket import (
    TicketReadDTO, TicketUpdateDTO, TicketWithMessagesDTO,
)
from app.domain.enums.statuses import TicketStatus, SupportStatus
from app.domain.services import Services
from app.domain.use_cases.message import add_message
from app.infrastructure.formatters import time


async def create_ticket(
    services: Services,
    user_id: int,
    text: str,
) -> TicketReadDTO:
    old_ticket = await services.tickets.get_open_ticket_for_user(user_id)
    if old_ticket:
        await services.tickets.delete_by_id(old_ticket.id)

    ticket = await services.tickets.add(user_id=user_id)
    await add_message(
        services=services,
        ticket_id=ticket.id,
        telegram_id=user_id,
        text=text,
    )
    return ticket


async def take_ticket(
    services: Services,
    ticket_id: int,
    operator_tg_id: int,
) -> (TicketReadDTO, SupportReadDTO):
    upd_ticket = await services.tickets.update_open_by_id(
        ticket_id=ticket_id,
        upd_dto=TicketUpdateDTO(
            operator_tg_id=operator_tg_id,
            status=TicketStatus.IN_PROGRESS,
        ),
    )
    if not upd_ticket:
        return None, None

    upd_operator = await services.supports.update_by_tg_id(
        telegram_id=operator_tg_id,
        upd_dto=SupportUpdateDTO(status=SupportStatus.BUSY),
    )
    return upd_ticket, upd_operator


async def close_ticket(
    services: Services,
    ticket_id: int,
    operator_tg_id: int,
) -> TicketReadDTO | None:
    upd_ticket = await services.tickets.update_by_id(
        ticket_id=ticket_id,
        upd_dto=TicketUpdateDTO(status=TicketStatus.CLOSED),
    )
    await services.supports.update_by_tg_id(
        telegram_id=operator_tg_id,
        upd_dto=SupportUpdateDTO(status=SupportStatus.FREE),
    )
    return upd_ticket


def render_ticket_card(ticket: TicketWithMessagesDTO) -> str:
    if ticket.messages:
        history_text = "\n".join(
            f"[{time.format_time(msg.created_at, with_seconds=True)}] "
            f"{msg.sender_role.value}: {msg.text}"
            for msg in ticket.messages
        )
    else:
        history_text = "Пусто."

    return (
        f"📩 Тикет #{ticket.id}\n\n"
        f"Создан: {time.format_date(ticket.created_at)}\n"
        f"Статус: {ticket.status.value}\n\n"
        f"📝 История сообщений:\n{history_text}"
    )
