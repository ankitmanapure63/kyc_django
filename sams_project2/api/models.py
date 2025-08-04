# from django.db import models
# from django.contrib.auth.models import BaseUserManager, AbstractBaseUser, PermissionsMixin

# class UserDetailsManager(BaseUserManager):
#     def create_user(self, username, email, password=None, **extra_fields):
#         if not username:
#             raise ValueError('The Username is required')
#         if not email:
#             raise ValueError('The Email is required')

#         email = self.normalize_email(email)
#         user = self.model(username=username, email=email, **extra_fields)
#         user.set_password(password)
#         user.save(using=self._db)
#         return user

#     def create_superuser(self, username, email, password=None, **extra_fields):
#         extra_fields.setdefault('is_staff', True)
#         extra_fields.setdefault('is_superuser', True)
#         extra_fields.setdefault('role', 'admin')

#         return self.create_user(username, email, password, **extra_fields)


# class UserDetails(AbstractBaseUser, PermissionsMixin):
#     ROLE_CHOICES = (
#         ('admin', 'Admin'),
#         ('user', 'User'),
#         ('normal', 'Normal'),
#     )

#     user_id = models.CharField(max_length=100, unique=True)
#     username = models.CharField(max_length=150, unique=True)
#     email = models.EmailField(unique=True)
#     first_name = models.CharField(max_length=100)
#     last_name = models.CharField(max_length=100)
#     age = models.PositiveIntegerField(null=True, blank=True)
#     role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='normal')

#     is_active = models.BooleanField(default=True)
#     is_staff = models.BooleanField(default=False)

#     created_at = models.DateTimeField(auto_now_add=True)

#     objects = UserDetailsManager()

#     USERNAME_FIELD = 'username'
#     REQUIRED_FIELDS = ['email', 'first_name', 'last_name']

#     def __str__(self):
#         return f"{self.username} ({self.role})"


from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser, PermissionsMixin, User
import uuid


class UserDetailsManager(BaseUserManager):
    def create_user(self, username, email, password=None, **extra_fields):
        if not username:
            raise ValueError('The Username is required')
        if not email:
            raise ValueError('The Email is required')

        email = self.normalize_email(email)
        user = self.model(username=username, email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', 'admin')

        return self.create_user(username, email, password, **extra_fields)


class UserDetails(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('user', 'User'),
        ('normal', 'Normal'),
    )

    user_id = models.CharField(max_length=100, unique=True, default=uuid.uuid4, editable=False)
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.PositiveIntegerField(null=True, blank=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='normal')

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    objects = UserDetailsManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email', 'first_name', 'last_name']

    def __str__(self):
        return f"{self.username} ({self.role})"


# # watchlist/models.py

from django.conf import settings

class WatchlistMatch(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    entity_name = models.CharField(max_length=255)
    entity_id = models.CharField(max_length=100)
    match_type = models.CharField(max_length=50)
    source_url = models.URLField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} matched {self.match_type}"





# class OFACEntry(models.Model):
#     name = models.CharField(max_length=255)
#     sdn_type = models.CharField(max_length=100, blank=True, null=True)
#     program = models.CharField(max_length=255, blank=True, null=True)
#     remarks = models.TextField(blank=True, null=True)
#     nationality = models.CharField(max_length=100, blank=True, null=True)

#     def __str__(self):
#         return self.name
