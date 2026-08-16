import random

from django.core.cache import cache
from django.core.mail import send_mail
from django.conf import settings


# ================= GENERATE OTP =================

def generate_otp():
    """
    Generate a random 6-digit OTP.
    """
    return str(random.randint(100000, 999999))


# ================= SAVE OTP =================

def save_otp(email, otp):
    """
    Save OTP in Django cache for 5 minutes.
    """
    cache_key = f"otp_{email}"

    cache.set(
        cache_key,
        otp,
        timeout=300
    )


# ================= SEND OTP EMAIL =================

def send_email_otp(otp, email):
    """
    Send OTP to user's email.
    """

    subject = "Fashion Hub - Password Reset OTP"

    message = f"""
Hello,

You requested to reset your Fashion Hub account password.

Your OTP is:

{otp}

This OTP is valid for 5 minutes.

If you did not request a password reset, please ignore this email.

Regards,
Fashion Hub Team
"""

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [email],
        fail_silently=False,
    )