# from rest_framework.decorators import api_view, permission_classes
# from rest_framework.permissions import IsAuthenticated
# from rest_framework.response import Response
# from rest_framework import status
# from rest_framework_simplejwt.tokens import RefreshToken

# from .models import UserDetails
# from .serializers import (
#     UserDetailsSerializer,
#     UserCreateSerializer,
#     UserListSerializer
# )

# from django.contrib.auth import authenticate


# # Custom decorator for role-based access
# def role_required(allowed_roles):
#     def decorator(view_func):
#         def _wrapped_view(request, *args, **kwargs):
#             if not hasattr(request.user, 'role'):
#                 return Response({'detail': 'User role not defined'}, status=403)
#             if request.user.role not in allowed_roles:
#                 return Response({'detail': f'Access denied for role: {request.user.role}'}, status=403)
#             return view_func(request, *args, **kwargs)
#         return _wrapped_view
#     return decorator


# @api_view(['POST'])
# def login_view(request):
#     username = request.data.get('username')
#     password = request.data.get('password')
#     user = authenticate(request, username=username, password=password)

#     if user:
#         refresh = RefreshToken.for_user(user)
#         serializer = UserDetailsSerializer(user)
#         return Response({
#             'refresh': str(refresh),
#             'access': str(refresh.access_token),
#             'user': serializer.data
#         })
#     return Response({'detail': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)


# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
# @role_required(['admin'])
# def create_user(request):
#     serializer = UserCreateSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response({'message': 'User created successfully', 'user': serializer.data}, status=201)
#     return Response(serializer.errors, status=400)


# @api_view(['GET'])
# @permission_classes([IsAuthenticated])
# def role_based_view(request):
#     role = request.user.role

#     if role == 'admin':
#         return Response({'message': 'Admin can access this (Create, Read, Update, Delete)'})
#     elif role == 'user':
#         return Response({'message': 'User can access this (Create, Read, Update)'})
#     elif role == 'normal':
#         return Response({'message': 'Normal user can access this (Read only)'})
#     else:
#         return Response({'message': 'Invalid role or no permissions'}, status=403)

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from .models import UserDetails
from .serializers import (
    UserDetailsSerializer,
    UserCreateSerializer,
    UserListSerializer
)

from django.contrib.auth import authenticate


# Custom decorator for role-based access
def role_required(allowed_roles):
    def decorator(view_func):
        def _wrapped_view(request, *args, **kwargs):
            if not hasattr(request.user, 'role'):
                return Response({'detail': 'User role not defined'}, status=403)
            if request.user.role not in allowed_roles:
                return Response({'detail': f'Access denied for role: {request.user.role}'}, status=403)
            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator


@api_view(['POST'])
def login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(request, username=username, password=password)

    if user:
        refresh = RefreshToken.for_user(user)
        serializer = UserDetailsSerializer(user)
        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token),
            'user': serializer.data
        })
    return Response({'detail': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_user(request):
    # Check if the requesting user is admin
    if request.user.role != 'admin':
        # If non-admin is trying to assign a role, raise an error
        if 'role' in request.data:
            return Response({'detail': 'Only admin can assign roles.'}, status=403)
        
        # Set default role as 'user' for non-admins
        request.data._mutable = True  # Only needed if request.data is immutable (e.g. in Django <3.2)
        request.data['role'] = 'user'
        request.data._mutable = False

    serializer = UserCreateSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'User created successfully', 'user': serializer.data}, status=201)
    return Response(serializer.errors, status=400)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def role_based_view(request):
    role = request.user.role

    if role == 'admin':
        return Response({'message': 'Admin can access this (Create, Read, Update, Delete)'})
    elif role == 'user':
        return Response({'message': 'User can access this (Create, Read, Update)'})
    elif role == 'normal':
        return Response({'message': 'Normal user can access this (Read only)'})
    else:
        return Response({'message': 'Invalid role or no permissions'}, status=403)
        
# -------------------------------------------------------------------------------------



from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from api.models import WatchlistMatch  # Ensure this model is imported
from api.utils import check_watchlist  # Adjust path based on your project structure

@api_view(['POST'])
def register_user(request):
    data = request.data
    User = get_user_model()

    # Create user
    user = User.objects.create_user(
        username=data.get('username'),
        email=data['email'],
        password=data['password'],
        first_name=data.get('first_name', ''),
        last_name=data.get('last_name', '')
    )

    # Get full name for watchlist screening
    full_name = f"{user.first_name} {user.last_name}".strip()

    # Perform watchlist check
    matches = check_watchlist(full_name)

    # Save watchlist matches (if any)
    # Save watchlist matches (if any)
    for match in matches:
        WatchlistMatch.objects.get_or_create(
        user=user,
        entity_name=match.get("name"),
        entity_id=match.get("id"),
        match_type=match.get("dataset") or "unknown",  # fallback default
        source_url=(match.get("sources") or [{}])[0].get("url", "")
    )

        

    return Response({
        "message": "User registered successfully",
        "watchlist_matches": len(matches),
        "matched_entities": [m.get("name") for m in matches]
    })


