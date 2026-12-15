import json
import redis
from config import REDIS_URL

redis_client = None

if REDIS_URL:
    try:
        redis_client = redis.from_url(
            REDIS_URL,
            decode_responses=True,
            socket_timeout=5,
            retry_on_timeout=True,
        )
    except Exception:
        redis_client = None


CACHE_TTL = 60 * 30  # 30 minutes


def get_cache(key: str):
    if not redis_client:
        return None
    try:
        value = redis_client.get(key)
        if value:
            return json.loads(value)
    except Exception:
        return None


def set_cache(key: str, value: dict):
    if not redis_client:
        return
    try:
        redis_client.setex(key, CACHE_TTL, json.dumps(value))
    except Exception:
        pass
