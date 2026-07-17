from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import (
    User,
    Role,
    Permission,
    LoginAttempt,
    AuditLog
)


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    model = User

    list_display = (
        "email",
        "first_name",
        "last_name",
        "is_staff",
        "is_active",
    )

    list_filter = (
        "is_staff",
        "is_active",
        "email_verified",
    )

    search_fields = (
        "email",
        "first_name",
        "last_name",
    )

    ordering = (
        "email",
    )


    fieldsets = (
        (
            None,
            {
                "fields": (
                    "email",
                    "password",
                )
            }
        ),

        (
            "Personal Information",
            {
                "fields": (
                    "first_name",
                    "last_name",
                )
            }
        ),

        (
            "Roles",
            {
                "fields": (
                    "roles",
                )
            }
        ),

        (
            "Security",
            {
                "fields": (
                    "email_verified",
                    "failed_login_attempts",
                    "lockout_until",
                    "last_login_ip",
                )
            }
        ),

        (
            "Permissions",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                )
            }
        ),
    )


    add_fieldsets = (
        (
            None,
            {
                "classes": (
                    "wide",
                ),
                "fields": (
                    "email",
                    "password1",
                    "password2",
                    "is_staff",
                    "is_active",
                ),
            },
        ),
    )



@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "created_at",
    )


@admin.register(Permission)
class PermissionAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "codename",
    )


@admin.register(LoginAttempt)
class LoginAttemptAdmin(admin.ModelAdmin):

    list_display = (
        "email_attempted",
        "successful",
        "ip_address",
        "created_at",
    )


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "action",
        "created_at",
    )