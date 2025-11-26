from django.urls import path
from .views import LoginView,SignupView,VerifyOTPview,SendEmailVerification

urlpatterns = [
    path("login/", LoginView.as_view(), name="login"),
    path("sign-up/",SignupView.as_view(),name ="signup"),
    path("email/",SendEmailVerification.as_view(),name="email"),
    path("verify-otp/",VerifyOTPview.as_view(),name ="verifyotp")
]