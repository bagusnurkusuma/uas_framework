from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Barang, Penyewa, Persewaan
from .serializers import BarangSerializer, PenyewaSerializer, PersewaanSerializer
from rest_framework.permissions import AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

class BarangViewSet(viewsets.ModelViewSet):
    queryset = Barang.objects.all().order_by('-created_at')
    serializer_class = BarangSerializer
    permission_classes = [AllowAny]
    filter_backends = [filters.SearchFilter]
    search_fields = ['nama', 'kode']

class PenyewaViewSet(viewsets.ModelViewSet):
    queryset = Penyewa.objects.all().order_by('-created_at')
    serializer_class = PenyewaSerializer
    permission_classes = [AllowAny]
    filter_backends = [filters.SearchFilter]
    search_fields = ['nama', 'email', 'telepon']
    
    @action(detail=False, methods=['get'])
    def dengan_sewa_belum_kembali(self, request):
        """Return penyewa yang punya sewa belum kembali"""
        penyewa_ids = Persewaan.objects.filter(is_kembali=False).values_list('penyewa_id', flat=True).distinct()
        penyewa = Penyewa.objects.filter(id__in=penyewa_ids).order_by('-updated_at')
        serializer = self.get_serializer(penyewa, many=True)
        return Response(serializer.data)

class PersewaanViewSet(viewsets.ModelViewSet):
    queryset = Persewaan.objects.select_related('penyewa', 'barang').all().order_by('-created_at')
    serializer_class = PersewaanSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_kembali', 'penyewa', 'barang']
    search_fields = ['penyewa__nama', 'barang__nama']
    ordering_fields = ['tanggal_pinjam', 'tanggal_kembali', 'created_at']
    
    @action(detail=False, methods=['get'])
    def belum_kembali(self, request):
        """Return hanya persewaan yang belum kembali"""
        persewaan = self.queryset.filter(is_kembali=False)
        serializer = self.get_serializer(persewaan, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def sudah_kembali(self, request):
        """Return hanya persewaan yang sudah kembali"""
        persewaan = self.queryset.filter(is_kembali=True)
        serializer = self.get_serializer(persewaan, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def tandai_kembali(self, request, pk=None):
        """Mark persewaan sebagai sudah kembali dengan tanggal kembali hari ini"""
        persewaan = self.get_object()
        if persewaan.is_kembali:
            return Response(
                {'detail': 'Persewaan sudah ditandai sebagai kembali.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        from django.utils import timezone
        # persewaan.tanggal_kembali = timezone.now().date()
        persewaan.is_kembali = True
        persewaan.save()
        serializer = self.get_serializer(persewaan)
        return Response(serializer.data)