from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BarangViewSet, PenyewaViewSet, PersewaanViewSet
from .auth_views import api_token_auth, api_logout

router = DefaultRouter()
router.register(r'barang', BarangViewSet, basename='barang')
router.register(r'penyewa', PenyewaViewSet, basename='penyewa')
router.register(r'persewaan', PersewaanViewSet, basename='persewaan')

urlpatterns = [
    path('', include(router.urls)),
    path('api-token-auth/', api_token_auth, name='api-token-auth'),
    path('auth/login/', api_token_auth, name='api-auth-login'),
    path('auth/logout/', api_logout, name='api-auth-logout'),
    path('bara/', api_token_auth, name='api-token-auth'),
]
