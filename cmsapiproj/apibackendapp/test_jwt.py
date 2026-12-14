

import os
import django
import time
# Step 1: Configure Django settings
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "cmsapiproj.settings"
)

# Step 2: Initialize Django
django.setup()

# Step 3: Import our JWT function
from apibackendapp.jwt_utils import (create_token,decode_header,decode_payload,validate_token,create_token_pair,validate_token)
from types import SimpleNamespace
# Step 4: Generate a token
token = create_token(
    user_id=1,
    username="Malathi",
    token_type="access",
    expiry_seconds=300
)

print("Generated JWT:")
print(token)

# Step 5: Check JWT structure
parts = token.split(".")

print("Number of parts:", len(parts))
header=decode_header(parts[0])
payload=decode_payload(parts[1])
print("Decoded header:",header)
print("Decoded payload:",payload)
decoded_data=validate_token(token)
print("validated token:",decoded_data)
expired_token=create_token(user_id=1,username="Malathi",token_type="access",expiry_seconds=0)
time.sleep(1)
try:
    validate_token(expired_token)
    print("Token is valid")
except ValueError as error:
    print("Validation error:",error)
user=SimpleNamespace(
    id=1,username="Malathi"
)
tokens=create_token_pair(user)
access_token=tokens["access_token"]
refresh_token=tokens["refresh_token"]
access_data=validate_token(access_token)
refresh_data=validate_token(refresh_token)
print("Access token type:",access_data["token_type"])
print("Refresh token type:",refresh_data["token_type"])
print("same user:",access_data["user_id"]==refresh_data["user_id"])
print("Different token IDs:",access_data["jti"]!=refresh_data["jti"])
print("Refresh token has longer expiry:",refresh_data["exp"]>access_data["exp"])