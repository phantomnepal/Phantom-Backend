from rest_framework.views import APIView
from rest_framework.response import Response
from core.models.product_model.categories import Category
# import cloudinary.uploader
from core.mixins.admin_user_mixin import AdminUserMixin
from core.serializers.category_serializer import CategorySerializer

class CategoryAPIView(APIView,AdminUserMixin):
    authentication_classes=[]
    permission_classes=[]
    def get(self,request):
        try:
            _,error=self.get_user_or_error(request)
            if (error):
                return error
            category = Category.objects.all()
            serializer= CategorySerializer(category,many=True)
            return Response({"status": "success", "data": serializer.data})
        except Exception as e:
            return Response({"status":"error","error":str(e)},status=500)  

    def post(self, request):
        try:
            _, error = self.get_user_or_error(request)

            serializer = CategorySerializer(data=request.data)

            if serializer.is_valid():
                serializer.save()

                return Response({
                    "status": "success",
                    "message": "Category Created Successfully",
                    "category": serializer.data
                }, status=201)

            return Response({
                "status": "error",
                "errors": serializer.errors
            }, status=400)

        except Exception as e:
            return Response({
                "status": "error",
                "error": str(e)
            }, status=500)
