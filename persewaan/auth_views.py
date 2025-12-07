from django.contrib.auth import authenticate, get_user_model
from rest_framework import permissions, status
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response

User = get_user_model()

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def api_token_auth(request):
    username_or_email = request.data.get('username') or request.data.get('email')
    password = request.data.get('password')
    if not username_or_email or not password:
        return Response({'detail': 'username/email and password required'}, status=status.HTTP_400_BAD_REQUEST)

    # Try authenticate using username first
    user = authenticate(request, username=username_or_email, password=password)
    if user is None:
        # Try find by email and authenticate
        try:
            user_obj = User.objects.get(email=username_or_email)
        except User.DoesNotExist:
            user_obj = None
        if user_obj and user_obj.check_password(password):
            user = user_obj

    if not user:
        return Response({'detail': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
    if not user.is_active:
        return Response({'detail': 'User inactive'}, status=status.HTTP_403_FORBIDDEN)

    token, _ = Token.objects.get_or_create(user=user)
    return Response({'token': token.key, 'user_id': user.id, 'username': user.username})

@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def api_logout(request):
    Token.objects.filter(user=request.user).delete()
    return Response({'detail': 'Logged out'})