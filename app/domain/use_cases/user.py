from app.domain.enums.roles import UserRole
from app.domain.services import Services


async def get_user_role(
    services: Services,
    telegram_id: int,
    admin_ids: list[int] | None = None,
) -> UserRole:
    if admin_ids and telegram_id in admin_ids:
        return UserRole.ADMIN
    if await services.supports.exist_by_tg_id(telegram_id):
        return UserRole.SUPPORT
    return UserRole.USER
