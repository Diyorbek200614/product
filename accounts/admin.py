from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Qo'shimcha ma'lumotlar", {'fields': ('phone_number', 'birth_date', 'role')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Qo'shimcha ma'lumotlar", {'fields': ('email', 'phone_number', 'birth_date', 'role')}),
    )
    list_display = ['username', 'email', 'phone_number', 'role', 'is_staff']
