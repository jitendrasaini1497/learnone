from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

# Register your models here.

@admin.register(User)
class CustomUserAdmin(UserAdmin):


    list_display = (
        'username',
        'email',
        'role',
        'instructor_approved',
        'is_staff'
    )


    fieldsets = UserAdmin.fieldsets + (
        ("Additional Information", {"fields": ("role",'instructor_approved')}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Additional Information", {"fields": ("role",)}),
    )