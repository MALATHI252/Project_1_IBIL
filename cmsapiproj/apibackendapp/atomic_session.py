from .redis_client import redis_client
ROTATE_REFRESH_SESSION_SCRIPT= """
local stored_hash=redis.call("GET",KEYS[1])
if not stored_hash then
    return 0
end
if stored_hash~=ARGV[1] then 
    return 0
end
redis.call("DEL",KEYS[1])
return 1
"""
def rotate_refresh_session(jti, incoming_token_hash):
    key = f"refresh_session:{jti}"
    result = redis_client.eval(
        ROTATE_REFRESH_SESSION_SCRIPT,
        1,
        key,
        incoming_token_hash
    )
    return result == 1