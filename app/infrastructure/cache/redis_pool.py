import logging

import redis
from redis.asyncio import Redis

logger = logging.getLogger(__name__)


async def get_redis_pool(dsn: str) -> redis.asyncio.Redis:
    redis_pool: redis.asyncio.Redis = Redis.from_url(dsn)

    version = await redis_pool.info("server")
    logger.info("Connected to Redis, %s", version["redis_version"])

    return redis_pool
