from typing import Any

from aiogram.types import CallbackQuery, Message
from aiogram_dialog import DialogManager, ShowMode
from aiogram_dialog.widgets.input import MessageInput
from aiogram_dialog.widgets.kbd import Button

from app.bot.dialogs.helpers.services import get_services
from app.bot.dialogs.helpers.states import get_fsm, set_state, clear_state
from app.bot.dialogs.helpers.tickets import set_ticket_id, get_ticket_id
from app.bot.dialogs.states.support import ModerateSG
from app.domain.use_cases.message import add_message
from app.domain.use_cases.ticket import take_ticket, close_ticket


async def write_ticket_id(
    callback: CallbackQuery,
    widget: Any,
    manager: DialogManager,
    item_id: str,
):
    set_ticket_id(manager, int(item_id))
    await manager.next()


async def refresh_list(
    callback: CallbackQuery,
    button: Button,
    manager: DialogManager,
):
    manager.show_mode = ShowMode.EDIT
    await callback.answer("Список обновлен.")


async def take_for_moderation(
    callback: CallbackQuery,
    button: Button,
    manager: DialogManager,
):
    services = get_services(manager)
    ticket_id = get_ticket_id(manager)

    upd_ticket, upd_operator = await take_ticket(
        services=services,
        ticket_id=ticket_id,
        operator_tg_id=callback.from_user.id,
    )

    if not upd_ticket:
        return

    fsm = get_fsm(manager)
    await set_state(fsm, ModerateSG.HANDLING_TICKET)

    await manager.event.bot.send_message(
        chat_id=upd_ticket.user_id,
        text=f"Здравствуйте! Я {upd_operator.name}.\n"
             f"Подождите, пожалуйста, сейчас я вам отвечу. 📝"
    )
    await callback.answer("Вы взяли тикет в работу.")
    await manager.next()


async def moderate_handler(
    message: Message,
    message_input: MessageInput,
    manager: DialogManager,
) -> None:
    services = get_services(manager)
    ticket_id = get_ticket_id(manager)

    ticket = await services.tickets.get_by_id(ticket_id)
    await add_message(
        services=services,
        ticket_id=ticket.id,
        telegram_id=message.from_user.id,
        text=message.text,
    )

    await manager.event.bot.send_message(
        chat_id=ticket.user_id,
        text=message.text,
    )
    manager.show_mode = ShowMode.NO_UPDATE


async def close_moderate_ticket(
    callback: CallbackQuery,
    button: Button,
    manager: DialogManager,
):
    services = get_services(manager)
    ticket_id = get_ticket_id(manager)

    upd_ticket = await close_ticket(
        services=services,
        ticket_id=ticket_id,
        operator_tg_id=callback.from_user.id,
    )
    await manager.event.bot.send_message(
        chat_id=upd_ticket.user_id,
        text="Ваш тикет был закрыт. Спасибо за обращение!",
    )

    fsm = get_fsm(manager)
    await clear_state(fsm)

    await manager.done()
