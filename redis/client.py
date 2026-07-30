# Redis connection manager

import redis
from config.settings import settings

redis_client = redis.Redis.from_url(settings.REDIS_URL, decode_responses=True)

def get_redis():
    """
    Get the Redis client instance.
    """
    return redis_client