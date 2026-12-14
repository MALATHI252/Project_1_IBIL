# from .session_utils import (
#     store_refresh_session,
#     get_refresh_session,
#     delete_refresh_session
# )
# store_refresh_session("abc123", "hashed_token_example", 60)
# print("Before deletion:",get_refresh_session("abc123"))
# result = delete_refresh_session("abc123")
# print("Deletion result:",result)
# print("After deletion:",get_refresh_session("abc123"))
# from .redis_client import redis_client
# import time
# from .session_utils import (
#     store_refresh_session,get_refresh_session
# )
# store_refresh_session("test123","sample_hash",10)
# print("Stored value:",get_refresh_session("test123"))
# print("Remaining time:",redis_client.ttl("refresh_session:test123"))
# time.sleep(11)
# print("After expiry:", get_refresh_session("test123"))
# from .session_utils import (save_refresh_token_session,get_refresh_session)
# from .token_hash import(hash_refresh_token)
# refresh_token="sample_refresh_token_123"
# save_refresh_token_session("session001",refresh_token,60)
# stored_hash=get_refresh_session("session001")
# print("Original token:",refresh_token)
# print("Stored hash:",stored_hash)
# print("Generated hash:",hash_refresh_token(refresh_token))
# print("Hashes match:",stored_hash==hash_refresh_token(refresh_token))
# from .session_utils import(save_refresh_token_session,verify_refresh_session)
# refresh_token="sample_refresh_token_123"
# save_refresh_token_session("session001",refresh_token,60)
# result1=verify_refresh_session("session001","refresh_token")
# result2=verify_refresh_session("session001","wrong_refresh_token")
# result3=verify_refresh_session("wrong_session","refresh_token")
# print("Correct token:",result1)
# print("Wrong token:",result2)
# print("Wrong session:",result3)
from apibackendapp.token_hash import hash_refresh_token
from apibackendapp.session_utils import (
    save_refresh_token_session,
    get_refresh_session,
    verify_refresh_session
)

refresh_token = "sample_refresh_token_123"
jti = "debug_session_001"
# Step 1: Generate hash directly
original_hash = hash_refresh_token(refresh_token)
print("Original hash:", original_hash)
# Step 2: Store the session
save_refresh_token_session(
    jti,
    refresh_token,
    60
)
# Step 3: Retrieve the stored hash
stored_hash = get_refresh_session(jti)
print("Stored hash:", stored_hash)
# Step 4: Generate hash again
new_hash = hash_refresh_token(refresh_token)
print("New hash:", new_hash)
# Step 5: Compare
print("Original == Stored:", original_hash == stored_hash)
print("Original == New:", original_hash == new_hash)
# Step 6: Verify
print("Verification:", verify_refresh_session(jti, refresh_token))