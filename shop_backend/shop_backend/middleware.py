import jwt
import os
from dotenv import load_dotenv
from django.contrib.auth.models import User
from rest_framework import authentication
from rest_framework.exceptions import AuthenticationFailed
from django.contrib.auth import get_user_model
from django.db.models import Q

load_dotenv()

User = get_user_model()


class JWTAuthentication(authentication.BaseAuthentication):
    def authenticate(self, request):
        header = request.headers.get("Authorization")

        if not header or not header.startswith("Token "):
            return None  # allow unauthenticated views

        token = header.split(" ")[1]

        try:
            payload = jwt.decode(token, os.getenv("JWT_SECRET_KEY"), algorithms=["HS256"])
        except jwt.ExpiredSignatureError:
            raise AuthenticationFailed("Token expired")
        except jwt.InvalidTokenError:
            raise AuthenticationFailed("Invalid token")

        user = User.objects.get(id=payload["user_id"])
        return (user, payload)



class MultiFieldBackend:
    def authenticate(self, request, username=None, password=None, **kwargs):
        identifier = username  # Django always passes username=<value>
        user = None

        try:
            user = User.objects.get(
                Q(username=username) |
                Q(email=username) |
                Q(phone=username)
            )
        except User.DoesNotExist:
            return None
        
        if not user.is_verified:
            return None 

        if user and user.check_password(password):
            return user

        return None