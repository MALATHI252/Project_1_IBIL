
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "cmsapiproj.settings")
django.setup()

from types import SimpleNamespace

from apibackendapp.auth_service import create_user_tokens
from apibackendapp.jwt_utils import validate_token
from apibackendapp.session_utils import verify_refresh_session
from apibackendapp.redis_client import redis_client


# Temporary test user
user = SimpleNamespace(
    id=1,
    username="Malathi"
)

# Generate tokens and save refresh session
tokens = create_user_tokens(user)

access_token = tokens["access_token"]
refresh_token = tokens["refresh_token"]

# Validate both tokens
access_data = validate_token(access_token)
refresh_data = validate_token(refresh_token)

# Get refresh token ID
jti = refresh_data["jti"]

# Check Redis session
session_verified = verify_refresh_session(
    jti,
    refresh_token
)

# Check Redis expiry
ttl = redis_client.ttl(f"refresh_session:{jti}")

print("Access token generated:", bool(access_token))
print("Refresh token generated:", bool(refresh_token))
print("Access token type:", access_data["token_type"])
print("Refresh token type:", refresh_data["token_type"])
print("Redis session verified:", session_verified)
print("Redis TTL:", ttl)

