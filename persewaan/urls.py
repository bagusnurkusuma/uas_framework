from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import BarangViewSet, PenyewaViewSet, PersewaanViewSet
from .auth_views import api_token_auth, api_logout

router = DefaultRouter()
router.register(r'barang', BarangViewSet, basename='barang')
router.register(r'penyewa', PenyewaViewSet, basename='penyewa')
router.register(r'persewaan', PersewaanViewSet, basename='persewaan')

urlpatterns = [
    path('api/', include(router.urls)),
    path('api/api-token-auth/', api_token_auth, name='api-token-auth'),
    path('api/auth/login/', api_token_auth, name='api-auth-login'),
    path('api/auth/logout/', api_logout, name='api-auth-logout'),
]