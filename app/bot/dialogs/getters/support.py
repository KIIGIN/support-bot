from aiogram_dialog import DialogManager

from app.bot.dialogs.helpers.supports import (
    get_support_id,
    get_current_field,
    get_new_support_dto,
    set_new_support_dto,
    get_support_dto,
)
from app.domain.dtos.support import SupportUpdateDTO, SupportPreviewDTO, SupportCreateDTO
from app.domain.services import Services


async def get_supports(
    dialog_manager: DialogManager,
    services: Services,
    **kwargs,
):
    supports = await services.supports.get_all()
    return {"supports": supports}


async def get_support_preview(
    dialog_manager: DialogManager,
    services: Services,
    **kwargs,
):
    support_id = get_support_id(dialog_manager)
    support = await services.supports.get_by_id(support_id)

    return {"preview": SupportPreviewDTO.from_model(support)}


async def get_support_fields(
    dialog_manager: DialogManager,
    **kwargs,
):
    dto = get_new_support_dto(dialog_manager)
    if not dto:
        dto = SupportCreateDTO(name="", tg_id=0).model_dump(mode="json")
        set_new_support_dto(dialog_manager, dto)

    support_fields = [
        {"label": "Имя", "key": "name"},
        {"label": "Telegram ID", "key": "tg_id"},
    ]

    current_key = get_current_field(dialog_manager)
    current_label = None

    fields = []
    for field in support_fields:
        value = dto.get(field["key"]) or "-"
        fields.append({
            "key": field["key"],
            "label": field["label"],
            "value": value,
        })
        if field["key"] == current_key:
            current_label = field["label"]

    return {
        "fields": fields,
        "current_label": current_label,
    }


async def get_edit_fields(dialog_manager: DialogManager, services: Services, **kwargs):
    support_id = get_support_id(dialog_manager)
    if not support_id:
        support_id = dialog_manager.start_data.get("support_id")

    support = get_support_dto(dialog_manager)

    if not support and support_id:
        support = await services.supports.get_by_id(support_id)
        support = support.model_dump(mode="json")
        from app.bot.dialogs.helpers.supports import set_support_dto
        set_support_dto(dialog_manager, support)

    dto = SupportUpdateDTO(
        name=support.get("name"),
    ).model_dump(mode="json")

    support_fields = [
        {"label": "Имя", "key": "name"},
    ]

    current_key = dialog_manager.dialog_data.get("current_field")
    current_label = None

    fields = []
    for field in support_fields:
        value = dto.get(field["key"]) or "-"
        fields.append({
            "key": field["key"],
            "label": field["label"],
            "value": value,
        })
        if field["key"] == current_key:
            current_label = field["label"]

    return {
        "fields": fields,
        "current_label": current_label,
    }
