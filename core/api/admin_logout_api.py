from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework import status

from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError


class AdminLogoutAPIView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        refresh_token = request.COOKIES.get("refresh_token")
        print(refresh_token)

        if not refresh_token:
            return Response(
                {"message": "Refresh token is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            token = RefreshToken(refresh_token)

            # Blacklist the refresh token
            token.blacklist()

        except TokenError:
            # Already expired or blacklisted
            pass

        return Response(
            {"message": "Logged out successfully"},
            status=status.HTTP_200_OK
        )