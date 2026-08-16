from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import UserProfile

# Register your models here.

@admin.register(UserProfile)
class UserProfileAdmin(UserAdmin):
    model = UserProfile

    # ================= LIST VIEW =================
    list_display = ('email', 'cnic', 'phone', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active')

    search_fields = ('email', 'cnic', 'phone')
    ordering = ('email',)

    # ================= DETAIL VIEW =================
    fieldsets = (
        (None, {
            'fields': ('email', 'password')
        }),
        ('Personal Info', {
            'fields': ('cnic', 'phone', 'address', 'marital_status')
        }),
        ('Permissions', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),
        ('Important Dates', {
            'fields': ('last_login', 'date_joined')
        }),
    )

    # ================= ADD USER FORM =================
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': (
                'email',
                'cnic',
                'phone',
                'address',
                'marital_status',
                'password1',
                'password2',
                'is_staff',
                'is_active'
            ),
        }),
    )

    # ================= SAFETY =================
    readonly_fields = ('last_login', 'date_joined')

