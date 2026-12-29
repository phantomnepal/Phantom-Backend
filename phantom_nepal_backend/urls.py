"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from core.api.admin_auth_api import AdminLoginAPIView
from core.api.product_api import ProductAPIView
from core.api.refresh_token_check_api import AdminAuthCheckView
from core.api.auth_refresh_access_token_api import AdminRefreshAccessTokenView
from core.api.admin_users_api import AdminUsersApiView
from core.api.admin_logout_api import AdminLogoutAPIView
from core.api.product_apis.category_api import CategoryAPIView
urlpatterns = [
    path('admin/', admin.site.urls),
    # Admin Login API
    path('api/admin/login/', AdminLoginAPIView.as_view(), name='admin-login'),
    # Refresh token check API
    path("api/admin/auth/check/",AdminAuthCheckView.as_view()),
    #  Refresh Access Token API 
     path("api/admin/refresh/access-token/", AdminRefreshAccessTokenView.as_view(),name="refresh-access-token"),

      #Admin Users API
    path("api/admin/users/", AdminUsersApiView.as_view(), name="admin-users"),
    path("api/admin/users/<int:id>/",AdminUsersApiView.as_view(), name="admin-users-by-id"),
    path("api/admin/edit/<int:id>/",AdminUsersApiView.as_view(), name="admin-user-edit-by-id"),
    path("api/admin/delete/<int:id>/",AdminUsersApiView.as_view(), name="admin-user-delete-by-id"),
    # Logout API
    path("api/admin/logout/",AdminLogoutAPIView.as_view(), name="admin-user-logout"),
    #Product related APIs
    path("api/admin/product/categories/",CategoryAPIView.as_view(),name="get-product-category"),
    path("api/admin/product/update-categories/<int:id>/",CategoryAPIView.as_view(),name="update-product-category"),
]


