from aiogram_dialog import DialogManager

from app.domain.dtos.ticket import TicketPreviewDTO
from app.domain.enums.statuses import TicketStatus
from app.domain.services import Services
from app.domain.use_cases.ticket import render_ticket_card
from app.bot.dialogs.helpers.tickets import get_ticket_id


async def get_waiting_tickets(
    dialog_manager: DialogManager,
    services: Services,
    **kwargs,
):
    tickets = await services.tickets.list_open_with_messages()
    previews = [TicketPreviewDTO.from_model(t) for t in tickets]
    return {"tickets": previews}


async def get_ticket_info(
    dialog_manager: DialogManager,
    services: Services,
    **kwargs,
):
    ticket_id = get_ticket_id(dialog_manager)

    ticket = await services.tickets.get_with_messages(ticket_id) if ticket_id else None
    text = render_ticket_card(ticket) if ticket else "Тикет был удален."

    return {
        "ticket": ticket,
        "text": text,
        "can_be_take": (ticket is not None) and
                       (ticket.status == TicketStatus.WAITING),
    }
