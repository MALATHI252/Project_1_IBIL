from .redis_client import redis_client
# Store refresh token in Redis
def store_refresh_token(user_id, refresh_token, expiry_seconds):
    key = f"refresh_token:{user_id}"
    redis_client.setex(
        key,
        expiry_seconds,
        refresh_token
    )
    return True
# Get refresh token from Redis
def get_refresh_token(user_id):
    key = f"refresh_token:{user_id}"
    refresh_token = redis_client.get(key)
    return refresh_token
# Delete refresh token from Redis
def delete_refresh_token(user_id):
    key = f"refresh_token:{user_id}"
    redis_client.delete(key)
    return True
# Check whether refresh token exists
def check_refresh_token(user_id, refresh_token):
    stored_token = get_refresh_token(user_id)
    if stored_token is None:
        return False
    if stored_token != refresh_token:
        return False
    return True
# TESTING SECTION
if __name__ == "__main__":
    test_user_id = 1
    test_token = "sample_refresh_token_123"
    print("Storing refresh token...")
    store_refresh_token(
        test_user_id,
        test_token,
        300
    )
    print("Stored token:", get_refresh_token(test_user_id))
    print("Token verification:",
          check_refresh_token(test_user_id, test_token))
    print("Deleting refresh token...")
    delete_refresh_token(test_user_id)
    print("Token after deletion:", get_refresh_token(test_user_id))
