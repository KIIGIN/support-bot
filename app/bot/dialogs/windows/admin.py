from aiogram_dialog import Dialog, Window
from aiogram_dialog.widgets.input import MessageInput
from aiogram_dialog.widgets.kbd import (
    Row, Button, ScrollingGroup, Select, Cancel, Start, Back,
)
from aiogram_dialog.widgets.text import Const, Format

from app.bot.dialogs.getters.support import (
    get_supports, get_support_preview, get_support_fields, get_edit_fields,
)
from app.bot.dialogs.handlers.admin_dialog import (
    select_field, write_operator_id, process_field_value,
    add_support, delete_support, save_support, edit_button,
)
from app.bot.dialogs.states.admin import (
    AdminAddOperatorSG, AdminMenuSG, AdminOperatorsSG, AdminEditSupportSG,
)

admin_menu_dialog = Dialog(
    Window(
        Const("Выберите действие:"),
        Row(
            Start(
                Const("Список операторов"),
                state=AdminOperatorsSG.VIEWING_LIST,
                id="view_btn",
            ),
        ),
        state=AdminMenuSG.CHOOSING_ACTION,
    ),
)

admin_operators_dialog = Dialog(
    Window(
        Const("Список операторов:"),
        ScrollingGroup(
            Select(
                Format("{item.tg_id} | {item.name}"),
                id="scroll",
                item_id_getter=lambda item: item.id,
                items="supports",
                on_click=write_operator_id,
            ),
            id="supports_scroll",
            hide_on_single_page=True,
            width=1,
            height=5,
        ),
        Row(
            Start(
                Const("Добавить"),
                state=AdminAddOperatorSG.CHOOSING_FIELD,
                id="add_btn",
            ),
            Cancel(Const("Вернуться")),
        ),
        state=AdminOperatorsSG.VIEWING_LIST,
        getter=get_supports,
    ),

    Window(
        Format(
            "Имя: {preview.name}\n"
            "Telegram ID: {preview.tg_id}\n\n"
            "Последняя активность: {preview.updated_at}"
        ),
        Row(
            Button(
                Const("Изменить"),
                id="edit_btn",
                on_click=edit_button,
            ),
            Button(
                Const("Удалить"),
                id="delete_btn",
                on_click=delete_support,
            ),
        ),
        Back(Const("Вернуться")),
        state=AdminOperatorsSG.VIEWING_INFO,
        getter=get_support_preview,
    ),
)

add_support_dg = Dialog(
    Window(
        Const("Выберите поле:"),
        ScrollingGroup(
            Select(
                Format("{item[label]} : {item[value]}"),
                id="scroll",
                item_id_getter=lambda item: item["key"],
                items="fields",
                on_click=select_field,
            ),
            id="supports_scroll",
            hide_on_single_page=True,
            width=1,
            height=5,
        ),
        Row(
            Button(
                Const("Добавить"),
                id="add_btn",
                on_click=add_support,
            ),
            Cancel(Const("Отмена")),
        ),
        state=AdminAddOperatorSG.CHOOSING_FIELD,
        getter=get_support_fields,
    ),
    Window(
        Format("Введите значение для {current_label}:"),
        MessageInput(process_field_value),
        Row(
            Back(Const("Отмена")),
        ),
        state=AdminAddOperatorSG.ENTERING_VALUE,
        getter=get_support_fields,
    ),
)

edit_support_dg = Dialog(
    Window(
        Const("Выберите поле для изменения:"),
        ScrollingGroup(
            Select(
                Format("{item[label]} : {item[value]}"),
                id="edit_scroll",
                item_id_getter=lambda item: item["key"],
                items="fields",
                on_click=select_field,
            ),
            id="edit_supports_scroll",
            hide_on_single_page=True,
            width=1,
            height=5,
        ),
        Row(
            Button(
                Const("Сохранить"),
                id="save_btn",
                on_click=save_support,
            ),
            Cancel(Const("Отмена")),
        ),
        state=AdminEditSupportSG.CHOOSING_FIELD,
        getter=get_edit_fields,
    ),
    Window(
        Format("Введите новое значение для {current_label}:"),
        MessageInput(process_field_value),
        Back(Const("Вернуться")),
        state=AdminEditSupportSG.ENTERING_VALUE,
        getter=get_edit_fields,
    ),
)
