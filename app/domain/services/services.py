from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.services.modules import (
    TicketService, SupportService, MessageService,
)
from app.infrastructure.database.repositories import (
    TicketRepository, SupportRepository, MessageRepository,
)


class Services:
    def __init__(self, session: AsyncSession):
        self.session = session

        support_repo = SupportRepository(session)
        message_repo = MessageRepository(session)
        ticket_repo = TicketRepository(session)

        self.supports = SupportService(support_repo)
        self.tickets = TicketService(ticket_repo)
        self.messages = MessageService(message_repo)
