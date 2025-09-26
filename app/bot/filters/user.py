from aiogram.filters import BaseFilter
from aiogram.types import User, Message

from app.domain.enums.roles import UserRole
from app.domain.services import Services
from app.domain.use_cases.user import get_user_role


class IsRole(BaseFilter):
    def __init__(self, user_roles: list[UserRole]):
        self._user_roles = user_roles

    async def __call__(
        self,
        event: Message,
        services: Services,
        admin_ids: list[int],
    ) -> bool:
        user: User | None = event.from_user
        if not user:
            return False

        user_role = await get_user_role(services, user.id, admin_ids)
        return user_role in self._user_roles
