from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
# Create your models here.




class CustomUserModel(AbstractUser):

    username = models.CharField(
        max_length=150,
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^[A-Za-z0-9._]+$',
                message="Username can only contain letters, numbers, dots, and underscores."
            )
        ]
    )    
    phone = models.CharField(
        max_length=10,
        validators=[
            RegexValidator(regex=r'^\d{10}$',message="Phone number must be exactly 10 digits.")
        ], null=True, blank=True, unique=True
        )
    
    is_verified = models.BooleanField(default=False)

    class Meta:
        db_table = "user"
