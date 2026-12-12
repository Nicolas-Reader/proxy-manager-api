
from fastapi import HTTPException
from redis.asyncio import Redis


async def check_rate_limit(
        redis: Redis,
        key: str,
        limit: int,
        window: int,
    ):

    script = """
    local count = redis.call('INCR', KEYS[1])

    if count == 1 then
        redis.call('EXPIRE', KEYS[1], ARGV[1])
    end

    local ttl = redis.call('TTL', KEYS[1])

    return {count, ttl}
    """

    count, ttl = await redis.eval(script, 1, key, window)

    if count > limit: raise HTTPException(
        status_code=429,
        detail="Too many requests",
        headers={"Retry-After": str(ttl)}
    )