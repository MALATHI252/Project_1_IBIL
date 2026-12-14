from .token_hash import hash_refresh_token
refresh_token="my_sample_refresh_token"
result=hash_refresh_token(refresh_token)
print("original token:",refresh_token)
print("Hashed token:",result)