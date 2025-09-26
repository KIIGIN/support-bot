import logging
from typing import Callable, Awaitable, Any

from aiogram import BaseMiddleware
from aiogram.types import Update
from sqlalchemy.exc import IntegrityError

from app.domain.services import Services

logger = logging.getLogger(__name__)


class ServicesMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[Update, dict[str, Any]], Awaitable[Any]],
        event: Update,
        data: dict[str, Any],
    ) -> Any:
        session_factory = data.get("session_factory")

        if not session_factory:
            logger.error("Session factory not found")
            raise RuntimeError("Session factory is required for ServicesMiddleware")

        async with session_factory.get_async_session() as session:
            data["services"] = Services(session)
            try:
                result = await handler(event, data)
                await session.commit()
            except IntegrityError as e:
                logger.exception(f"IntegrityError: {e}")
                await session.rollback()
