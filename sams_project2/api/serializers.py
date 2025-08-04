from rest_framework import serializers
from .models import UserDetails
from django.contrib.auth.hashers import make_password


class UserDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserDetails
        fields = [
            'user_id',
            'username',
            'password',
            'email',
            'first_name',
            'last_name',
            'age',
            'role',
        ]
        extra_kwargs = {
            'password': {'write_only': True},
        }

    def create(self, validated_data):
        validated_data['password'] = make_password(validated_data['password'])
        return super().create(validated_data)


class UserCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserDetails
        fields = [
            'username',
            'password',
            'email',
            'first_name',
            'last_name',
            'age',
            'role',
        ]
        
        extra_kwargs = {
            'password': {'write_only': True},
        }

    def create(self, validated_data):
        validated_data['password'] = make_password(validated_data['password'])
        return super().create(validated_data)


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)


class RoleUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserDetails
        fields = ['role']


class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserDetails
        exclude = ['password']
