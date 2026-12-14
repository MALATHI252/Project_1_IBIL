import hmac
from .redis_client import redis_client
from .token_hash import hash_refresh_token

def store_refresh_session(jti,token_hash,expiry_seconds):
    key=f"refresh_session:{jti}"
    redis_client.set(
        key,token_hash,ex=expiry_seconds
    )
    return True
def get_refresh_session(jti):
    key=f"refresh_session:{jti}"
    token_hash=redis_client.get(
        key
    )
    return token_hash
def delete_refresh_session(jti):
    key=f"refresh_session:{jti}"
    result=redis_client.delete(
    key
    )
    return result
def save_refresh_token_session(jti,refresh_token,expiry_seconds):
    token_hash=hash_refresh_token(refresh_token)
    store_refresh_session(jti,token_hash,expiry_seconds)
    return True
def verify_refresh_session(jti,refresh_token):
    stored_hash=get_refresh_session(jti)
    # print("Stored hash:",stored_hash)
    if stored_hash is None:
        return False
    incoming_hash=hash_refresh_token(refresh_token)
    # print("incoming hash:",incoming_hash)
    # print("Same hash:",stored_hash==incoming_hash)
    if not hmac.compare_digest(stored_hash,incoming_hash):
        return False
    return True
        