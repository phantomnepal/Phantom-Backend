from rest_framework.views import APIView
from rest_framework.response import Response
from core.models.admin_users import AdminUser
from core.mixins.admin_user_mixin import AdminUserMixin
from core.serializers.admin_users_serializer import AdminUsersSerializer
import bcrypt
from django.utils import timezone
class AdminUsersApiView(APIView, AdminUserMixin):
    authentication_classes = []
    permission_classes = []

    def get(self, request,id=None):
        try:
            _, error = self.get_user_or_error(request)
            if error:
                return error
            if id is not None:
                admin_users=AdminUser.objects.filter(admin_user_id=id)
                if not admin_users.exists():
                    return Response({
                        "status": "error",
                        "message": "Admin user not found"
                    }, status=404)
            else:
                admin_users = AdminUser.objects.filter(deleted_at__isnull=True)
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

    def patch(self, request, id=None):
        try:
            if id is None:
                return Response({
                    "error": "User id is required"
                }, status=400)

            _, error = self.get_user_or_error(request)

            if error:
                return error

            user = AdminUser.objects.get(
                admin_user_id=id,
            )

            serializer = AdminUsersSerializer(
                user,
                data=request.data,
                partial=True
            )

            if serializer.is_valid():

                # Hash password only if a new password is provided
                if "password_hash" in serializer.validated_data:
                    raw_password = serializer.validated_data["password_hash"]

                    hashed_password = bcrypt.hashpw(
                        raw_password.encode("utf-8"),
                        bcrypt.gensalt()
                    ).decode("utf-8")

                    serializer.validated_data["password_hash"] = hashed_password
                    print(hashed_password)

                serializer.save(updated_at=timezone.now())

                return Response({
                    "message": "User updated successfully",
                    "data": serializer.data
                }, status=200)

            return Response(
                serializer.errors,
                status=400
            )

        except AdminUser.DoesNotExist:
            return Response({
                "error": "User not found"
            }, status=404)

        except Exception as e:
            return Response({
                "error": "Something went wrong",
                "message": str(e)
            }, status=500)

    def delete(self,request,id=None):
        try:
            _, error = self.get_user_or_error(request)

            if error:
                return error

            user=AdminUser.objects.get(admin_user_id=id)
            if not user:
                return Response({
                    "status":"Failed",
                    "error":"Admin user not found"
                },status=404)
            user.deleted_at=timezone.now()
            user.save(update_fields=["deleted_at"])
            return Response({
                "status":"Success",
                "message":"Admin User deleted Successfully"
            },status=200)
        
        except Exception as e:
            return Response(
                {
                    "status":"Failed",
                    "error":str(e)

                },
                status=500
            )