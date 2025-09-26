from aiogram.enums import ContentType
from aiogram_dialog import Dialog, Window
from aiogram_dialog.widgets.input import MessageInput
from aiogram_dialog.widgets.kbd import (
    ScrollingGroup, Select, Back, Row, Button,
)
from aiogram_dialog.widgets.text import Const, Format

from app.bot.dialogs.getters.ticket import get_ticket_info, get_waiting_tickets
from app.bot.dialogs.handlers.support_dialog import (
    write_ticket_id, refresh_list, moderate_handler,
    take_for_moderation, close_moderate_ticket,
)
from app.bot.dialogs.states.support import ModerateSG

support_moderation_dg = Dialog(
    Window(
        Const("Активные тикеты:"),
        ScrollingGroup(
            Select(
                Format("{item.created_at} | {item.preview}"),
                id="tickets_select",
                item_id_getter=lambda item: item.id,
                items="tickets",
                on_click=write_ticket_id,
            ),
            id="tickets_scroll",
            hide_on_single_page=True,
            width=1,
            height=5,
        ),
        Button(
            Const("Обновить"),
            id="refresh_btn",
            on_click=refresh_list,
        ),
        state=ModerateSG.VIEWING_TICKETS,
        getter=get_waiting_tickets,
    ),

    Window(
        Format("{text}"),
        Row(
            Button(
                Const("Взять в работу"),
                id="take_btn",
                on_click=take_for_moderation,
                when="can_be_take",
            ),
            Back(Const("Вернуться")),
        ),
        state=ModerateSG.VIEWING_TICKET,
        getter=get_ticket_info,
    ),

    Window(
        Format("{text}"),
        MessageInput(
            moderate_handler,
            content_types=[ContentType.TEXT],
        ),
        Button(
            Const("Закрыть тикет"),
            id="close_btn",
            on_click=close_moderate_ticket,
        ),
        state=ModerateSG.HANDLING_TICKET,
        getter=get_ticket_info,
    )
)
