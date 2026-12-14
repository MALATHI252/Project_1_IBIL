import uuid

from .atomic_session import rotate_refresh_session
from .session_utils import store_refresh_session
from .token_hash import hash_refresh_token
from .redis_client import redis_client


# Generate a unique session ID
jti = str(uuid.uuid4())

# Sample refresh token for testing only
refresh_token = "sample_refresh_token_123"

# Generate its hash
token_hash = hash_refresh_token(refresh_token)

# Store the session in Redis
store_refresh_session(jti, token_hash, 300)

print("Session stored:", redis_client.exists(
    f"refresh_session:{jti}"
))

# First rotation attempt
first_result = rotate_refresh_session(jti, token_hash)
print("First rotation:", first_result)

# Second rotation attempt with the same token
second_result = rotate_refresh_session(jti, token_hash)
print("Second rotation:", second_result)