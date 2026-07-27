import os

import redis
from dotenv import load_dotenv

load_dotenv()

REDIS_URL = os.getenv("REDIS_URL")

redis_client = redis.from_url(REDIS_URL)


def ping_redis():
    try:
        redis_client.ping()
        return True
    except Exception:
        return False