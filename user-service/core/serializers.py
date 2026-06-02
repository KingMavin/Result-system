# core/serializers.py
from rest_framework import serializers
from .models import User


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role',
                  'first_name', 'last_name', 'date_joined']


class AdminUserSerializer(serializers.ModelSerializer):
    """Includes is_active so admin can see and toggle user status."""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role',
                  'first_name', 'last_name', 'is_active', 'date_joined']