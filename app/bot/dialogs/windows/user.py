from aiogram.enums import ContentType
from aiogram_dialog import Dialog, Window
from aiogram_dialog.widgets.input import MessageInput
from aiogram_dialog.widgets.kbd import Button, Cancel, Start
from aiogram_dialog.widgets.text import Const, Format

from app.bot.dialogs.getters.ticket import get_ticket_info
from app.bot.dialogs.handlers.user_dialog import (
    writing_handler, waiting_handler, delete_handler,
)
from app.bot.dialogs.states.user import MainMenuSG, CreatingTicketSG

user_menu_dg = Dialog(
    Window(
        Const("Добро пожаловать! Чем могу помочь?"),
        Start(
            Const("Задать вопрос"),
            id="add_btn",
            state=CreatingTicketSG.WRITING_QUESTION,
        ),
        state=MainMenuSG.CHOOSING_ACTION,
    )
)

ticket_creating_dg = Dialog(
    Window(
        Const("Опишите проблему:"),
        MessageInput(
            writing_handler,
            content_types=[ContentType.TEXT],
        ),
        Cancel(Const("Вернуться")),
        state=CreatingTicketSG.WRITING_QUESTION,
    ),

    Window(
        Format("Тикет #{ticket.id} создан. Пожалуйста, ожидайте..."),
        MessageInput(
            waiting_handler,
            content_types=[ContentType.TEXT],
        ),
        Button(
            Const("Удалить тикет"),
            id="delete_btn",
            on_click=delete_handler,
        ),
        state=CreatingTicketSG.WAITING_RESPONSE,
        getter=get_ticket_info,
    ),
)
