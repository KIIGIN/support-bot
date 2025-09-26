from aiogram_dialog import DialogManager


def set_support_id(manager: DialogManager, support_id: int) -> None:
    manager.dialog_data["support_id"] = support_id


def get_support_id(manager: DialogManager) -> int | None:
    return manager.dialog_data.get("support_id")


def set_current_field(manager: DialogManager, key: str) -> None:
    manager.dialog_data["current_field"] = key


def get_current_field(manager: DialogManager) -> str | None:
    return manager.dialog_data.get("current_field")


def get_new_support_dto(manager: DialogManager) -> dict | None:
    return manager.dialog_data.get("new_support")


def set_new_support_dto(manager: DialogManager, dto: dict) -> None:
    manager.dialog_data["new_support"] = dto


def get_support_dto(manager: DialogManager) -> dict | None:
    return manager.dialog_data.get("support")


def set_support_dto(manager: DialogManager, dto: dict) -> None:
    manager.dialog_data["support"] = dto
