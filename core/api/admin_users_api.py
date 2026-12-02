from rest_framework.views import APIView
from rest_framework.response import Response
from core.models.admin_users import AdminUser
from core.mixins.admin_user_mixin import AdminUserMixin
from core.serializers.admin_users_serializer import AdminUsersSerializer
import bcrypt
class AdminUsersApiView(APIView, AdminUserMixin):
    authentication_classes = []
    permission_classes = []

    def get(self, request):
        try:
            _, error = self.get_user_or_error(request)
            if error:
                return error
            admin_users = AdminUser.objects.all()
            serializer = AdminUsersSerializer(admin_users, many=True)
            return Response({"status": "success", "data": serializer.data})
        except Exception as e:
            return Response({"status": "error", "error": str(e)}, status=500)

    def post(self, request):
        try:
            _, error = self.get_user_or_error(request)

            if error:
                return error

            serializer = AdminUsersSerializer(data=request.data)

            if not serializer.is_valid():
                return Response({
                    "status": "Failed",
                    "error": serializer.errors
                }, status=400)

            raw_password = serializer.validated_data["password_hash"]

            
            hashed_password = bcrypt.hashpw(
                raw_password.encode("utf-8"),
                bcrypt.gensalt()
            ).decode("utf-8")

            serializer.validated_data["password_hash"] = hashed_password

            admin_user = serializer.save()

            return Response({
                "status": "success",
                "message": "Admin user created successfully.",
                "data": AdminUsersSerializer(admin_user).data
            }, status=201)

        except Exception as e:
            return Response({
                "status": "Failed",
                "error": str(e)
            }, status=500)