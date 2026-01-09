from redis_client import get_redis_client
redis_client=get_redis_client()

def add_message(user_id:str,message:str)-> None:
    key=f"chat:(user_id)"
    redis_client.lpush(key,message)

def get_recent_message(user_id:str,limit:int=5)-> None:
    key=f"chat:(user_id)"
    return redis_client.lrange(key,0,limit-1)
