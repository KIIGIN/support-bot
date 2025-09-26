from enum import Enum


class TicketStatus(str, Enum):
    WAITING = "В ожидании"
    IN_PROGRESS = "В работе"
    CLOSED = "Закрыт"


class SupportStatus(str, Enum):
    FREE = "Свободен"
    BUSY = "Занят"
