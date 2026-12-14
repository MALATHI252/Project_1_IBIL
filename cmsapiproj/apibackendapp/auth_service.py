from django.conf import settings

from .jwt_utils import create_token, validate_token
from .session_utils import save_refresh_token_session


def create_user_tokens(user):

    # Generate access and refresh tokens
    access_token = create_token(
        user.id,
        user.username,
        "access",
        settings.ACCESS_TOKEN_EXPIRY
    )

    refresh_token = create_token(
        user.id,
        user.username,
        "refresh",
        settings.REFRESH_TOKEN_EXPIRY
    )

    # Read refresh token payload
    refresh_data = validate_token(refresh_token)

    # Get unique token ID
    jti = refresh_data["jti"]

    # Store refresh token session in Redis
    save_refresh_token_session(
        jti,
        refresh_token,
        settings.REFRESH_TOKEN_EXPIRY
    )

    return {
        "access_token": access_token,
        "refresh_token": refresh_token
    }


