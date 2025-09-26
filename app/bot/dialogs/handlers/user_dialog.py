from aiogram.types import Message, CallbackQuery
from aiogram_dialog import DialogManager, ShowMode
from aiogram_dialog.widgets.input import MessageInput
from aiogram_dialog.widgets.kbd import Button

from app.bot.dialogs.helpers.services import get_services
from app.bot.dialogs.helpers.states import set_state, clear_state, get_fsm
from app.bot.dialogs.helpers.tickets import set_ticket_id, get_ticket_id
from app.bot.dialogs.states.user import CreatingTicketSG
from app.domain.enums.statuses import TicketStatus
from app.domain.services import Services
from app.domain.use_cases.message import add_message
from app.domain.use_cases.ticket import create_ticket


async def writing_handler(
    message: Message,
    message_input: MessageInput,
    manager: DialogManager,
) -> None:
    services = get_services(manager)

    ticket = await create_ticket(
        services=services,
        user_id=message.from_user.id,
        text=message.text,
    )
    set_ticket_id(manager, ticket.id)

    fsm = get_fsm(manager)
    await set_state(fsm, CreatingTicketSG.WAITING_RESPONSE)
    await manager.next()


async def waiting_handler(
    message: Message,
    message_input: MessageInput,
    manager: DialogManager,
):
    services: Services = get_services(manager)
    ticket_id = get_ticket_id(manager)

    ticket = await services.tickets.get_by_id(ticket_id)
    if ticket.status == TicketStatus.CLOSED:
        await manager.done()
        fsm = get_fsm(manager)
        await clear_state(fsm)
        return
    if ticket.status == TicketStatus.IN_PROGRESS and ticket.operator_tg_id:
        await manager.event.bot.send_message(
            chat_id=ticket.operator_tg_id,
            text=f"Тикет #{ticket.id}: {message.text}",
        )

    await add_message(
        services=services,
        ticket_id=ticket_id,
        telegram_id=message.from_user.id,
        text=message.text,
    )

    manager.show_mode = ShowMode.EDIT


async def delete_handler(
    callback: CallbackQuery,
    button: Button,
    manager: DialogManager,
) -> None:
    services: Services = get_services(manager)
    ticket_id = get_ticket_id(manager)

    ticket = await services.tickets.get_by_id(ticket_id)
    if ticket.status != TicketStatus.WAITING and ticket.operator_tg_id:
        await callback.answer("Тикет взят в работу и не может быть удален.")
        return

    await services.tickets.delete_by_id(ticket_id)

    await manager.event.bot.send_message(
        chat_id=callback.from_user.id,
        text="Ваш тикет удалён.",
    )
    await manager.reset_stack()
