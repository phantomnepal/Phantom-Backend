from rest_framework.views import APIView
from rest_framework.response import Response
from core.models.product_model.categories import Category
import cloudinary.uploader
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
            if (error):
                     return error

            serializer = CategorySerializer(data=request.data)

            if serializer.is_valid():
                image=serializer.validated_data.get("image_file")
                if image:
                    result=cloudinary.uploader.upload(
                        image,
                        folder="phantom_categories"
                    )
                    serializer.validated_data["image_url"] = result["secure_url"]

                    serializer.validated_data["cloudinary_public_id"] = result["public_id"]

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

    def patch(self, request, id=None):
        try:
            _, error = self.get_user_or_error(request)

            if error:
                return error

            if id is None:
                return Response({
                    "status": "error",
                    "error": "Category Id is required"
                }, status=400)

            try:
                category = Category.objects.get(id=id)
            except Category.DoesNotExist:
                return Response({
                    "status": "error",
                    "error": "Category not found"
                }, status=404)

            serializer = CategorySerializer(
                category,
                data=request.data,
                partial=True
            )

            if serializer.is_valid():

                image = serializer.validated_data.get("image_file")

                if image:

                    # If an existing image is available, replace it.
                    if category.cloudinary_public_id:

                        result = cloudinary.uploader.upload(
                            image,
                            public_id=category.cloudinary_public_id,
                            overwrite=True,
                            invalidate=True
                        )

                    #  upload a new image, if image is not present for the category
                    else:

                        result = cloudinary.uploader.upload(
                            image,
                            folder="phantom_categories"
                        )

                    serializer.validated_data["image_url"] = result["secure_url"]

                    serializer.validated_data["cloudinary_public_id"] = result["public_id"]

                serializer.save()

                return Response({
                    "status": "success",
                    "message": "Category Updated Successfully",
                    "category": serializer.data
                }, status=200)

            return Response({
                "status": "error",
                "errors": serializer.errors
            }, status=400)

        except Exception as e:
            return Response({
                "status": "error",
                "error": str(e)
            }, status=500)

