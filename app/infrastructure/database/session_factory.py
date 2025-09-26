import logging
from contextlib import asynccontextmanager
from typing import AsyncGenerator

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine

logger = logging.getLogger(__name__)


class SessionFactory:
    def __init__(self, dsn: str):
        self.dsn = dsn
        self.engine = None
        self.async_session_maker = None

    async def initialize(self):
        self.engine = create_async_engine(
            self.dsn,
            pool_pre_ping=True
        )
        self.async_session_maker = async_sessionmaker(
            self.engine,
            expire_on_commit=False,
            class_=AsyncSession,
            autoflush=False,
        )

        async with self.engine.connect() as conn:
            version = await conn.execute(text("SELECT version()"))
            logger.info("Connected to PostgreSQL, %s", version.scalar_one())

    @asynccontextmanager
    async def get_async_session(self) -> AsyncGenerator[AsyncSession, None]:
        if not self.async_session_maker:
            logger.error("SessionFactory not initialized.")
            raise RuntimeError("SessionFactory not initialized. Call initialize() first.")

        async with self.async_session_maker() as session:
            yield session
