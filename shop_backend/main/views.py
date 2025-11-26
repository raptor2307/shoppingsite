from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import authenticate
from main.utils.jwt_manager import generate_access_token, generate_refresh_token
from rest_framework.views import APIView
from rest_framework.response import Response
from main.serializers import SignupSerializer
import random
from main.redisclient import redis_client
from django.core.mail import send_mail
from main.utils.email import mask_email
from django.contrib.auth import get_user_model

# Create your views here.

User = get_user_model()

class LoginView(APIView):
    def post(self, request):
        username = request.data.get("username") 
        password = request.data.get("password")

        if not username or not password:
            return Response({"hasError": True,
                            "errorCode": 1001,
                            "message": "username and password required",
                            "debugMessage": None,
                            "response": None}, 
                            status=200)

        user = authenticate(username=username, password=password)
        if not user:
            return Response({"hasError": True,
                            "errorCode": 1002,
                            "message": "Invalid Username or password",
                            "debugMessage": None,
                            "response": None}, status=200)

        token = generate_access_token(user.id)

        return Response({"hasError": False,
                         "errorCode": -1,
                        "message": "Login Successfully",
                        "debugMessage": None,
                        "response": token}, status=200)
    


class SignupView(APIView):
    def post(self, request):
        serializer = SignupSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({"hasError": True,
                            "errorCode": 1002,
                            "message": "signup unsuccessfull",
                            "debugMessage": None,
                            "response": serializer.errors}, status=200)
        
        user = serializer.save()
        otp = str(random.randint(100000, 999999))
        redis_key = f"otp:{user.email}"
        redis_client.set(redis_key, otp, ex=600)

        send_mail(
            subject="Your OTP Verification Code",
            message=f"Your OTP is {otp}. It expires in 10 minutes.",
            from_email="no-reply@yourapp.com",
            recipient_list=[user.email]
        )

        return Response({
            "hasError": False,
            "message": "OTP sent to email",
            "response": {"email": mask_email(user.email)}
        }, status=200)

        
    

class SendEmailVerification(APIView):
    def post(self,request):
        email = request.data.get("email")
        
        user = User.objects.get(email=email)

        if user.is_verified == False:
            otp = str(random.randint(100000, 999999))
            redis_key = f"otp:{user.email}"
            redis_client.set(redis_key, otp, ex=600)

            send_mail(
                subject="Your OTP Verification Code",
                message=f"Your OTP is {otp}. It expires in 10 minutes.",
                from_email="no-reply@yourapp.com",
                recipient_list=[user.email]
            )

            return Response({
                "hasError": False,
                "message": "OTP sent to email",
                "response": {"email": mask_email(user.email)}
            }, status=200)
        return Response({
                "hasError": False,
                "message": "Email already verified",
                "response": {"email": mask_email(user.email)}
            }, status=200)


class VerifyOTPview(APIView):
    def post(self,request):
        email = request.data.get("email")
        otp = request.data.get("otp")

        key = f"otp:{email}"
        stored_otp = redis_client.get(key)

        if not stored_otp:
            return Response({
            "hasError": False,
            "errorCode":1002,
            "message": "OTP expired or not found"
            }, status=200)

        if otp != stored_otp:
            return Response({
            "hasError": True,
            "errorCode": 1002,
            "message": "Invalid OTP"
            }, status=200)
        
        redis_client.delete(key)

        user = User.objects.get(email=email)
        user.is_verified = True
        user.save()

        token = generate_access_token(user.id)

        return Response({
            "message": "Verified successfully",
            "jwt": token
        })