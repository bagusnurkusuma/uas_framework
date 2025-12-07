"""
URL configuration for rental project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView

# use custom token view that accepts username/email + AllowAny
from persewaan.auth_views import api_token_auth, api_logout

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('persewaan.urls')),
    path('api/', include('persewaan.api_urls')),
    # map frontend-friendly endpoints to custom auth view
    path('api/api-token-auth/', api_token_auth, name='api-token-auth'),
    path('api/auth/login/', api_token_auth, name='api-auth-login'),
    path('api/auth/logout/', api_logout, name='api-auth-logout'),
    # docs ...
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]