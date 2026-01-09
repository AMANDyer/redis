import redis
from typing import Any
def get_redis_client()-> Any:
    return redis.Redis(
        host="localhost",
        port=6379,
        decode_responses=True
    )