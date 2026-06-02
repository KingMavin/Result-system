# core/authentication.py
import jwt
from django.conf import settings
from rest_framework import authentication, exceptions


class JWTUser:
    """A lightweight user object built from the token — no database lookup."""
    def __init__(self, user_id, role, username):
        self.id = user_id
        self.role = role
        self.username = username
        self.is_authenticated = True


class JWTAuthentication(authentication.BaseAuthentication):
    def authenticate(self, request):
        header = request.headers.get('Authorization', '')

        if not header.startswith('Bearer '):
            return None  # No token — let the permission class reject it

        token = header.split(' ')[1]

        try:
            payload = jwt.decode(
                token,
                settings.JWT_SECRET_KEY,
                algorithms=['HS256']
            )
        except jwt.ExpiredSignatureError:
            raise exceptions.AuthenticationFailed('Token has expired')
        except jwt.InvalidTokenError:
            raise exceptions.AuthenticationFailed('Invalid token')

        user = JWTUser(
            user_id=payload['user_id'],
            role=payload['role'],
            username=payload.get('username', '')
        )
        return (user, None)