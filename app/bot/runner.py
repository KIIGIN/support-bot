import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.base import DefaultKeyBuilder
from aiogram.fsm.storage.redis import RedisStorage
from aiogram_dialog import setup_dialogs
from aiogram_dialog.api.entities import DIALOG_EVENT_NAME

from app.bot.dialogs.windows.admin import (
    admin_menu_dialog, admin_operators_dialog, add_support_dg, edit_support_dg,
)
from app.bot.dialogs.windows.support import support_moderation_dg
from app.bot.dialogs.windows.user import user_menu_dg, ticket_creating_dg
from app.bot.routers.commands import commands_router
from app.bot.middlewares.services import ServicesMiddleware
from app.infrastructure.cache.redis_pool import get_redis_pool
from app.infrastructure.database.session_factory import SessionFactory
from app.settings import settings

logger = logging.getLogger(__name__)


async def main():
    bot = Bot(
        token=settings.bot.token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )

    storage: RedisStorage = RedisStorage(
        await get_redis_pool(settings.redis.dsn(database=0)),
        key_builder=DefaultKeyBuilder(with_destiny=True),
    )
    dp = Dispatcher(storage=storage)

    session_factory = SessionFactory(settings.postgres.dsn)
    await session_factory.initialize()

    dp.workflow_data.update(
        session_factory=session_factory,
        admin_ids=settings.bot.admin_ids,
    )

    dp.include_routers(
        commands_router,
        user_menu_dg,
        ticket_creating_dg,
        support_moderation_dg,
        admin_menu_dialog,
        admin_operators_dialog,
        add_support_dg,
        edit_support_dg,
    )

    logger.info("Including middlewares")
    dp.update.middleware(ServicesMiddleware())

    logger.info("Including error middlewares")
    dp.errors.middleware(ServicesMiddleware())

    logger.info("Setting up dialogs")
    bg_factory = setup_dialogs(dp)

    logger.info("Including observers middlewares")
    dp.observers[DIALOG_EVENT_NAME].outer_middleware(ServicesMiddleware())

    try:
        await asyncio.gather(
            dp.start_polling(
                bot,
                bg_factory=bg_factory,
            )
        )
    except Exception as e:
        logger.exception(e)
