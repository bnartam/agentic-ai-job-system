import redis
from app.config import REDIS_URL

redis_client = redis.from_url(REDIS_URL, decode_responses=True)

def save_memory(key: str, value: str):
    redis_client.set(key, value)

def get_memory(key: str):
    return redis_client.get(key)