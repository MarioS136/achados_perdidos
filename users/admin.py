from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ['username', 'email', 'bi', 'numero_estudante', 'is_staff', 'is_active']
    list_filter = ['is_staff', 'is_active', 'curso']
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('bi', 'numero_estudante', 'curso', 'bi_hash', 'is_validated')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('bi', 'numero_estudante', 'curso', 'bi_hash', 'is_validated')}),
    )
    search_fields = ['username', 'email', 'bi', 'numero_estudante']
    ordering = ['username']