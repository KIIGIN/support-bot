from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.domain.enums.statuses import TicketStatus
from app.infrastructure.database.models import Ticket
from app.infrastructure.database.repositories.base import BaseRepository
from app.infrastructure.formatters import time


class TicketRepository(BaseRepository[Ticket]):
    def __init__(self, session: AsyncSession):
        super().__init__(Ticket, session)

    async def list_open_with_messages(self) -> list[Ticket]:
        stmt = (
            select(Ticket)
            .options(selectinload(Ticket.messages))
            .where(
                Ticket.status == TicketStatus.WAITING,
                Ticket.operator_tg_id == None,
            )
        )
        result = await self.session.execute(stmt)
        return result.scalars().all()  # type: ignore

    async def get_with_messages(self, ticket_id: int) -> Ticket | None:
        stmt = (
            select(Ticket)
            .options(selectinload(Ticket.messages))
            .where(Ticket.id == ticket_id)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def update_one(self, *conditions, **kwargs) -> Ticket | None:
        stmt = (
            update(Ticket)
            .where(*conditions)
            .values(
                updated_at=time.utc_now(),
                **kwargs
            )
            .returning(Ticket)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
