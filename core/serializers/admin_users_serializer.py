from rest_framework import serializers
from core.models.admin_users import AdminUser


class AdminUsersSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        required=True,
        allow_blank=False,
        trim_whitespace=False,
        min_length=8,
        source="password_hash"
    )

    email = serializers.EmailField(
        required=True,
        allow_blank=False
    )

    class Meta:
        model = AdminUser
        fields = [
            "admin_user_id",
            "email",
            "password",
        ]
