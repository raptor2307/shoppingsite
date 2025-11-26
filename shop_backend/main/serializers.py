from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class SignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ["username", "first_name","last_name","email", "phone", "password"]

    def validate(self, attrs):
        # Additional validation if needed
        return attrs

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            first_name =validated_data["first_name"],
            last_name =validated_data["last_name"],
            email=validated_data["email"],
            phone=validated_data.get("phone"),
            password=validated_data["password"],
            is_verified=False
        )
        return user