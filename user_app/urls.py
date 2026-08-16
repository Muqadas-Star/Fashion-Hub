from django.urls import path

from .views import (
    signup_page,
    login_pg,
    logout_view,
    forgot_password_and_send_otp,
    verify_otp,
    new_password,
    dashboard_page,
)


app_name = "user_app"


urlpatterns = [

    # ================= AUTH =================

    path(
        "signup/",
        signup_page,
        name="signup_pg"
    ),

    path(
        "login/",
        login_pg,
        name="login_pg"
    ),

    path(
        "logout/",
        logout_view,
        name="logout_pg"
    ),

    # ================= PASSWORD RESET =================

    path(
        "forgot/",
        forgot_password_and_send_otp,
        name="forgot_pg"
    ),

    path(
        "verify/",
        verify_otp,
        name="verify_pg"
    ),

    path(
        "reset/",
        new_password,
        name="new_password_pg"
    ),

    # ================= DASHBOARD =================

    path(
        "dashboard/",
        dashboard_page,
        name="dash_pg"
    ),
]