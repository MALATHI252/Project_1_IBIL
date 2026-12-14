from rest_framework.parsers import MultiPartParser,FormParser
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .atomic_session import rotate_refresh_session
from .token_hash import hash_refresh_token
# Create your views here.
from .serializers import LoginSerializer,RegisterSerializer
from rest_framework.permissions import AllowAny,IsAuthenticated
from .auth_service import create_user_tokens
from .authentication import CustomJWTAuthentication
from .models import User
from .jwt_utils import validate_token
from .session_utils import(verify_refresh_session,delete_refresh_session)
# from .serializers import CustomTokenRefreshSerializer
class RegisterViewSet(APIView):
    permission_classes=[AllowAny]
    parser_classes=[MultiPartParser,FormParser]
    def post(self,request):
        serializer=RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user= serializer.save()
           
            return Response({"status":200,
                "message":"Registration successful",
                "data":{
                "username":user.username,
                "email":user.email }
            },status=status.HTTP_201_CREATED)    
        return Response({
            "status":400,
            "message":"Registration failed",
            "errors":serializer.errors},
                status=status.HTTP_400_BAD_REQUEST)    
class LoginViewSet(APIView):
    permission_classes=[AllowAny]
    def post(self,request):
        serializer=LoginSerializer(data=request.data)
        
        if serializer.is_valid():
            user=serializer.validated_data['user']
            tokens=create_user_tokens(user)
            image_url=None
            if user.profile_image:
                image_url=request.build_absolute_uri(
                    user.profile_image.url
                )
                
            response= Response({"status":200,
                    "message":"Login successful",
                    "data":{
                                 "username": user.username,
                                 "email":user.email,
                                 "profile_image": image_url,
                                 "access":tokens['access_token']
                                }
                },
                                status=status.HTTP_200_OK)
            response.set_cookie(
    key="refresh_token",
    value=tokens['refresh_token'],
    httponly=True,
    secure=False,
    samesite="Lax",
    max_age=604800,
    path="/api/"
)

            return response
            
        return Response({
                "status":400,
                "message":"Login failed",
                "errors":serializer.errors},status=status.HTTP_400_BAD_REQUEST
                )

class DashboardView(APIView):
    authentication_classes=[CustomJWTAuthentication]
    permission_classes=[IsAuthenticated]  
    def get(self,request):
        user=request.user
        image_url=None
        if user.profile_image:
            image_url=request.build_absolute_uri(user.profile_image.url)
        return Response({
            "status":200,
            "message":"Welcome to Dashboard",
            "data":{
                "username":user.username,
                "email":user.email,
                "profile_image":image_url}
        },status=status.HTTP_200_OK)
class CustomTokenRefreshView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        # refresh_token = request.data.get("refresh")
        refresh_token = request.COOKIES.get("refresh_token")
        if not refresh_token:
            return Response({
                "message": "Refresh token is required"
            }, status=status.HTTP_400_BAD_REQUEST)
        # Step 1: Validate the refresh token
        try:
            payload = validate_token(refresh_token)
        except (ValueError, TypeError, KeyError):
            return Response({
                "message": "Invalid or expired refresh token"
            }, status=status.HTTP_401_UNAUTHORIZED)
        # Step 2: Check token type
        if payload.get("token_type") != "refresh":
            return Response({
                "message": "Refresh token required"
            }, status=status.HTTP_401_UNAUTHORIZED)
        # Step 3: Verify the Redis session
        jti = payload.get("jti")
        incoming_token_hash = hash_refresh_token(refresh_token)
    #     print("REFRESH JTI:", jti)
    #     print("REDIS SESSION MATCH:",
    #   verify_refresh_session(jti, refresh_token))
        if not rotate_refresh_session(jti, incoming_token_hash):
            return Response({
        "message": "Refresh session not found or already used"
    }, status=status.HTTP_401_UNAUTHORIZED)
        # Step 4: Find the user
        try:
            user = User.objects.get(id=payload["user_id"])
        except User.DoesNotExist:
            return Response({
                "message": "User not found"
            }, status=status.HTTP_401_UNAUTHORIZED)
        # Step 5: Delete the old refresh session
        # delete_refresh_session(jti)
        # Step 6: Generate a new token pair
        tokens = create_user_tokens(user)
        response= Response({
            "status": 200,
            "message": "Token refreshed successfully",
            "data": {
                "access": tokens["access_token"],
                
            }
        }, status=status.HTTP_200_OK)
        response.set_cookie(
            key="refresh_token",
            value=tokens["refresh_token"],
            httponly=True,
    secure=False,
    samesite="Lax",
    max_age=604800,
    path="/api/"
        )
        return response
class LogoutView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        # refresh_token = request.data.get("refresh")
        refresh_token = request.COOKIES.get("refresh_token")
        if not refresh_token:
            return Response({
                "message": "Refresh token is required"
            }, status=status.HTTP_400_BAD_REQUEST)
        # Step 1: Validate refresh token
        try:
            payload = validate_token(refresh_token)
        except (ValueError, TypeError, KeyError):
            return Response({
                "message": "Invalid or expired refresh token"
            }, status=status.HTTP_401_UNAUTHORIZED)
        # Step 2: Check token type
        if payload.get("token_type") != "refresh":
            return Response({
                "message": "Refresh token required"
            }, status=status.HTTP_401_UNAUTHORIZED)
        # Step 3: Delete Redis session
        jti = payload.get("jti")
        deleted = delete_refresh_session(jti)
        if not deleted:
            return Response({
                "message": "Session not found or already logged out"
            }, status=status.HTTP_401_UNAUTHORIZED)
        response= Response({
            "status": 200,
            "message": "Logout successful"
        }, status=status.HTTP_200_OK)
        response.delete_cookie(
             key="refresh_token",
    path="/api/",
    samesite="Lax"
)
        return response