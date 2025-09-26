from aiogram_dialog import DialogManager


def set_ticket_id(manager: DialogManager, ticket_id: int) -> None:
    manager.dialog_data["ticket_id"] = ticket_id


def get_ticket_id(manager: DialogManager) -> int | None:
    return manager.dialog_data.get("ticket_id")
