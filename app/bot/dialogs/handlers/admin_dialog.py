from typing import Any

from aiogram.types import CallbackQuery, Message
from aiogram_dialog import DialogManager
from aiogram_dialog.widgets.input import MessageInput
from aiogram_dialog.widgets.kbd import Button
from pydantic import ValidationError

from app.bot.dialogs.helpers.services import get_services
from app.bot.dialogs.helpers.supports import (
    set_support_id,
    get_support_id,
    set_current_field,
    get_new_support_dto,
    set_new_support_dto,
    get_support_dto,
    set_support_dto,
)
from app.bot.dialogs.states.admin import AdminEditSupportSG
from app.domain.dtos.support import SupportCreateDTO, SupportUpdateDTO


async def write_operator_id(
    callback: CallbackQuery,
    widget: Any,
    manager: DialogManager,
    item_id: str,
):
    set_support_id(manager, int(item_id))
    await manager.next()


async def select_field(
    callback: CallbackQuery,
    widget: Any,
    manager: DialogManager,
    item_id: str,
):
    set_current_field(manager, item_id)
    await manager.next()


async def edit_button(
    callback: CallbackQuery,
    button: Button,
    manager: DialogManager,
):
    operator_id = get_support_id(manager)
    await manager.start(
        state=AdminEditSupportSG.CHOOSING_FIELD,
        data={"support_id": operator_id},
    )


async def delete_support(
    callback: CallbackQuery,
    button: Button,
    manager: DialogManager,
):
    services = get_services(manager)

    support_id = get_support_id(manager)
    is_deleted = await services.supports.delete_by_id(support_id)
    if not is_deleted:
        return

    await callback.answer("Оператор удален.")
    await manager.back()


async def process_field_value(
    message: Message,
    message_input: MessageInput,
    manager: DialogManager,
):
    key: str = manager.dialog_data["current_field"]

    dto = get_new_support_dto(manager)
    dto_type = "new_support"
    if dto is None:
        dto = get_support_dto(manager)
        dto_type = "support"

    try:
        if key == "tg_id":
            value = int(message.text)
        elif key == "name":
            value = message.text.strip()
        else:
            value = message.text

        dto[key] = value
        if dto_type == "new_support":
            set_new_support_dto(manager, dto)
        else:
            set_support_dto(manager, dto)

    except Exception as e:
        await message.answer(f"Некорректное значение: {e}")
        return

    await manager.back()


async def add_support(
    callback: CallbackQuery,
    button: Button,
    manager: DialogManager,
):
    services = get_services(manager)

    dto = manager.dialog_data["new_support"]

    try:
        dto = SupportCreateDTO.model_validate(dto)
    except ValidationError as e:
        await callback.answer(f"Ошибка: {e}")
        return

    await services.supports.add(
        telegram_id=dto.tg_id,
        name=dto.name,
    )

    await callback.answer("Оператор добавлен!")
    await manager.done()


async def save_support(
    callback: CallbackQuery,
    button: Button,
    manager: DialogManager,
):
    services = get_services(manager)

    dto = manager.dialog_data.get("support")
    if not dto:
        await callback.answer("Ошибка: нет данных для обновления")
        return

    support_id = get_support_id(manager)
    if not support_id:
        support_id = manager.start_data.get("support_id")
        if support_id:
            set_support_id(manager, support_id)
        else:
            await callback.answer("Ошибка: не удалось определить support_id")
            return
    await services.supports.update_by_id(
        support_id,
        SupportUpdateDTO.model_validate(dto),
    )

    await manager.done()
