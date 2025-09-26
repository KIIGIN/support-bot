from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database.models import Support
from app.infrastructure.database.repositories.base import BaseRepository


class SupportRepository(BaseRepository[Support]):
    def __init__(self, session: AsyncSession):
        super().__init__(Support, session)
