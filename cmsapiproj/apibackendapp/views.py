from rest_framework.parsers import MultiPartParser,FormParser
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
# Create your views here.
from .serializers import LoginSerializer,RegisterSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.views import TokenRefreshView
from .serializers import CustomTokenRefreshSerializer
class RegisterViewSet(APIView):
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
    
    def post(self,request):
        serializer=LoginSerializer(data=request.data)
        
        if serializer.is_valid():
            user=serializer.validated_data['user']
            image_url=None
            if user.profile_image:
                image_url=request.build_absolute_uri(
                    user.profile_image.url
                )
                
            return Response({"status":200,
                    "message":"Login successful",
                    "data":{
                                 "username": user.username,
                                 "email":user.email,
                                 "profile_image": image_url,
                                 "access":serializer.validated_data['access'],
                                 "refresh":serializer.validated_data['refresh']}
                },
                                status=status.HTTP_200_OK)
            
        return Response({
                "status":400,
                "message":"Login failed",
                "errors":serializer.errors},status=status.HTTP_400_BAD_REQUEST
                )

class DashboardView(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request):
        user=request.user
        return Response({
            "status":200,
            "message":"Welcome to Dashboard",
            "data":{
                "username":user.username,
                "email":user.email}
        },status=status.HTTP_200_OK)

from rest_framework.views import APIView
from rest_framework.response import Response

class TestRequestView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        print("REQUEST DATA:", request.data)
        print("CONTENT TYPE:", request.content_type)

        return Response({
            "received_data": request.data,
            "content_type": request.content_type
        })
class CustomTokenRefreshView(TokenRefreshView):
    serializer_class = CustomTokenRefreshSerializer