from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from .jwt_utils import validate_token
from .models import User
class CustomJWTAuthentication(BaseAuthentication):
    def authenticate(self, request):
        # Get Authorization header
        auth_header = request.headers.get("Authorization")
        if not auth_header:
            return None
        # Split Bearer and token
        parts = auth_header.split()
        if len(parts) != 2 or parts[0].lower() != "bearer":
            raise AuthenticationFailed(
                "Invalid Authorization header"
            )
        token = parts[1]
        # Vaidate JWT
        try:
            payload = validate_token(token)
        except (ValueError, TypeError, KeyError):
            raise AuthenticationFailed(
                "Invalid or expired access token"
            )
        # Only accept access tokens
        if payload.get("token_type") != "access":
            raise AuthenticationFailed(
                "Access token required"
            )
        # Find user in PostgreSQL
        try:
            user = User.objects.get(
                id=payload["user_id"]
            )
        except User.DoesNotExist:
            raise AuthenticationFailed(
                "User not found"
            )
        return (user, None)
    def authenticate_header(self, request):
        return "Bearer"
