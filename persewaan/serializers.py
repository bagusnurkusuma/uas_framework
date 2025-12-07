from rest_framework import serializers
from .models import Barang, Penyewa, Persewaan
from django.utils import timezone


class BarangSerializer(serializers.ModelSerializer):
    class Meta:
        model = Barang
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at',)


class PenyewaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Penyewa
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at',)


class PersewaanSerializer(serializers.ModelSerializer):
    is_kembali = serializers.BooleanField(read_only=True)
    total_harga = serializers.DecimalField(max_digits=14, decimal_places=2, read_only=True)

    class Meta:
        model = Persewaan
        fields = '__all__'
        read_only_fields = ('is_kembali', 'total_harga', 'created_at', 'updated_at',)

    def validate(self, data):
        # validate stok availability
        barang = data.get('barang') if 'barang' in data else self.instance.barang
        jumlah = data.get('jumlah') if 'jumlah' in data else (self.instance.jumlah if self.instance else 1)
        if barang and jumlah and jumlah > barang.stok:
            raise serializers.ValidationError({"jumlah": "Jumlah melebihi stok tersedia."})
        
        # date validation
        tanggal_pinjam = data.get('tanggal_pinjam', getattr(self.instance, 'tanggal_pinjam', None))
        tanggal_kembali = data.get('tanggal_kembali', getattr(self.instance, 'tanggal_kembali', None))
        if tanggal_kembali and tanggal_pinjam and tanggal_kembali < tanggal_pinjam:
            raise serializers.ValidationError({"tanggal_kembali": "Tanggal kembali harus >= tanggal pinjam."})
        return data

    def create(self, validated_data):
        instance = super().create(validated_data)
        return instance

    def update(self, instance, validated_data):
        instance = super().update(instance, validated_data)
        return instance