from aiogram_dialog import DialogManager

from app.domain.services import Services


def get_services(manager: DialogManager) -> Services:
    return manager.middleware_data.get("services")
