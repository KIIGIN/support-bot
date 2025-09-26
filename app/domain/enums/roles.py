from enum import Enum


class UserRole(str, Enum):
    ADMIN = "Админ"
    SUPPORT = "Поддержка"
    USER = "Пользователь"
