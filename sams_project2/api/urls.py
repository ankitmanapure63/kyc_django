# api/urls.py

from django.urls import path
from .views import *
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


urlpatterns = [
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('login/', login_view),
    # path('admin-view/', role_based_view),
    # path('create-user/', create_user_by_admin),
    path('create-user/', create_user, name='create-user'),
    path('register/', register_user),

]
