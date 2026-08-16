from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager


# ================= USER MANAGER =================
class UserManager(BaseUserManager):

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email is required")

        email = self.normalize_email(email)

        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        return self.create_user(email, password, **extra_fields)


# ================= USER MODEL =================
class UserProfile(AbstractUser):

    username = None  # remove username

    email = models.EmailField(unique=True)
    cnic = models.CharField(max_length=15)
    phone = models.CharField(max_length=15)
    address = models.TextField(blank=True, null=True)
    marital_status = models.CharField(max_length=10, blank=True, null=True)

    is_active = models.BooleanField(default=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['cnic', 'phone']  # ⚠ optional fields NOT required

    objects = UserManager()

    def __str__(self):
        return self.email