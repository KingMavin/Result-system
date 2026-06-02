# core/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import User
from .serializers import UserProfileSerializer, AdminUserSerializer


class ProfileView(APIView):
    """GET /api/profile/ — any logged-in user sees their own profile."""

    def get(self, request):
        try:
            user = User.objects.get(id=request.user.id)
        except User.DoesNotExist:
            return Response(
                {'error': 'User not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        serializer = UserProfileSerializer(user)
        return Response(serializer.data)


class AdminUserListView(APIView):
    """GET /api/users/ — admin only, returns all users."""

    def get(self, request):
        if request.user.role != 'admin':
            return Response(
                {'error': 'Forbidden', 'detail': 'Admin access required'},
                status=status.HTTP_403_FORBIDDEN
            )
        users = User.objects.all()
        serializer = AdminUserSerializer(users, many=True)
        return Response(serializer.data)


class AdminUserDetailView(APIView):
    """PATCH /api/users/<id>/ — admin only, update role or active status."""

    def patch(self, request, user_id):
        if request.user.role != 'admin':
            return Response(
                {'error': 'Forbidden', 'detail': 'Admin access required'},
                status=status.HTTP_403_FORBIDDEN
            )
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response(
                {'error': 'User not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        allowed_fields = {'role', 'is_active'}
        data = {k: v for k, v in request.data.items() if k in allowed_fields}

        serializer = AdminUserSerializer(user, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)