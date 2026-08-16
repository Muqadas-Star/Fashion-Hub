from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.core.cache import cache

from user_app import helper


UserProfile = get_user_model()


# ================= SIGNUP =================

def signup_page(request):

    if request.method == "POST":

        email = request.POST.get("email", "").strip()
        cnic = request.POST.get("cnic", "").strip()
        phone = request.POST.get("phone", "").strip()
        address = request.POST.get("address", "").strip()
        marital_status = request.POST.get("marital_status", "").strip()
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        # Password validation
        if password != confirm_password:
            messages.error(
                request,
                "Password and confirm password do not match!"
            )
            return redirect("user_app:signup_pg")

        # Email validation
        if UserProfile.objects.filter(email=email).exists():
            messages.error(request, "Email already exists!")
            return redirect("user_app:signup_pg")

        # Phone validation
        if UserProfile.objects.filter(phone=phone).exists():
            messages.error(request, "Phone number already exists!")
            return redirect("user_app:signup_pg")

        # CNIC validation
        if UserProfile.objects.filter(cnic=cnic).exists():
            messages.error(request, "CNIC already exists!")
            return redirect("user_app:signup_pg")

        # Create user with HASHED password
        user = UserProfile.objects.create_user(
            email=email,
            password=password,
            cnic=cnic,
            phone=phone,
            address=address,
            marital_status=marital_status
        )

        messages.success(
            request,
            "Account created successfully! Please login."
        )

        return redirect("user_app:login_pg")

    return render(request, "signup.html")


# ================= LOGIN =================

def login_pg(request):

    if request.method == "POST":

        email = request.POST.get("email", "").strip()
        password = request.POST.get("password")

        user = authenticate(
            request,
            email=email,
            password=password
        )

        if user is not None:

            login(request, user)

            messages.success(
                request,
                "Login successful!"
            )

            return redirect("index_pg")

        messages.error(
            request,
            "Invalid email or password!"
        )

        return redirect("user_app:login_pg")

    return render(request, "login.html")


# ================= DASHBOARD =================

@login_required(login_url="user_app:login_pg")
def dashboard_page(request):

    user = request.user

    return render(
        request,
        "dashboard.html",
        {
            "user_data": user
        }
    )


# ================= LOGOUT =================

def logout_view(request):

    logout(request)

    messages.success(
        request,
        "You have been logged out successfully."
    )

    return redirect("user_app:login_pg")


# ================= FORGOT PASSWORD =================

def forgot_password_and_send_otp(request):

    if request.method == "POST":

        email = request.POST.get("email", "").strip()

        # Check email
        if not UserProfile.objects.filter(email=email).exists():

            messages.error(
                request,
                "This email does not exist!"
            )

            return redirect("user_app:forgot_pg")

        try:

            # Generate OTP
            otp = helper.generate_otp()

            # Save OTP in cache
            helper.save_otp(email, otp)

            # Send OTP email
            helper.send_email_otp(otp, email)

            # Save email in session
            request.session["otp_email"] = email
            request.session["otp_verified"] = False

            messages.success(
                request,
                "OTP has been sent to your email."
            )

            return redirect("user_app:verify_pg")

        except Exception as e:

            messages.error(
                request,
                f"Unable to send OTP: {e}"
            )

            return redirect("user_app:forgot_pg")

    return render(request, "forgot.html")


# ================= VERIFY OTP =================

def verify_otp(request):

    session_email = request.session.get("otp_email")

    if not session_email:

        messages.error(
            request,
            "Session expired. Please request a new OTP."
        )

        return redirect("user_app:forgot_pg")

    if request.method == "POST":

        entered_otp = request.POST.get("otp", "").strip()

        cache_key = f"otp_{session_email}"

        saved_otp = cache.get(cache_key)

        # OTP expired
        if saved_otp is None:

            messages.error(
                request,
                "OTP expired. Please request a new one."
            )

            return redirect("user_app:forgot_pg")

        # OTP incorrect
        if entered_otp != str(saved_otp):

            messages.error(
                request,
                "Invalid OTP! Please try again."
            )

            return redirect("user_app:verify_pg")

        # OTP correct
        cache.delete(cache_key)

        request.session["otp_verified"] = True

        messages.success(
            request,
            "OTP verified successfully!"
        )

        return redirect("user_app:new_password_pg")

    return render(request, "otp_verification.html")


# ================= RESET PASSWORD =================

def new_password(request):

    session_email = request.session.get("otp_email")
    otp_verified = request.session.get("otp_verified", False)

    # Security check
    if not session_email or not otp_verified:

        messages.error(
            request,
            "Please verify OTP first."
        )

        return redirect("user_app:forgot_pg")

    if request.method == "POST":

        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")

        # Password match
        if new_password != confirm_password:

            messages.error(
                request,
                "Passwords do not match!"
            )

            return redirect("user_app:new_password_pg")

        # Get user
        try:
            user = UserProfile.objects.get(
                email=session_email
            )

        except UserProfile.DoesNotExist:

            messages.error(
                request,
                "User account not found."
            )

            return redirect("user_app:forgot_pg")

        # Set hashed password
        user.set_password(new_password)
        user.save()

        # Clear session
        request.session.pop("otp_email", None)
        request.session.pop("otp_verified", None)

        messages.success(
            request,
            "Password reset successful! Please login."
        )

        return redirect("user_app:login_pg")

    return render(request, "new_password.html")