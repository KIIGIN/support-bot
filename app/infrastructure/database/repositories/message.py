from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.models import Message
from app.infrastructure.database.repositories.base import BaseRepository


class MessageRepository(BaseRepository[Message]):
    def __init__(self, session: AsyncSession):
        super().__init__(Message, session)
