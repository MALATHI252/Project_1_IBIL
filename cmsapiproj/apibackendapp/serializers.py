from rest_framework import serializers
from django.contrib.auth.hashers import make_password,check_password
from .models import User
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.settings import api_settings
from rest_framework.exceptions import AuthenticationFailed
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    confirm_password=serializers.CharField(write_only=True)
    profile_image=serializers.ImageField(write_only=True)
    class Meta:
        model = User
        fields = ['username','email','password','confirm_password','profile_image']
    def validate(self,data):
        if data['password']!=data['confirm_password']:
            raise serializers.ValidationError(
                "passwords do not match"
            )
        return data
    def validate_username(self,value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError(
                "Username already exists"
            )
        return value
    def validate_email(self,value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "Email already exists"
            )
        return value
    def create(self, validated_data):
        validated_data.pop("confirm_password")
        validated_data['password']=make_password(
            validated_data['password']
        )
        return User.objects.create(**validated_data)
class LoginSerializer(serializers.Serializer):
    username=serializers.CharField()
    password=serializers.CharField(write_only=True)
    def validate(self,data):
        username=data.get('username')
        password=data.get('password')
        try:
            user=User.objects.get(username=username)
        except User.DoesNotExist:
            raise serializers.ValidationError(
                "invalid username or password"
            )
        if not check_password(password,user.password):
            raise serializers.ValidationError(
                "invalid username or password"
            )
        refresh=RefreshToken()
        refresh['user_id']=user.id
        
        data['user']=user
        data['refresh']=str(refresh)
        data['access']=str(refresh.access_token)
        return data
class CustomTokenRefreshSerializer(serializers.Serializer):
    refresh=serializers.CharField()
    def validate(self,attrs):
        refresh_token = RefreshToken(attrs['refresh'])
        user_id = refresh_token.get(api_settings.USER_ID_CLAIM)
        if user_id is None:
            raise AuthenticationFailed("User ID not found in token")

        try:
            User.objects.get(
                **{api_settings.USER_ID_FIELD: user_id}
            )
        except User.DoesNotExist:
            raise AuthenticationFailed("User not found")

        return {
            "access": str(refresh_token.access_token)
        }
        
       






  
