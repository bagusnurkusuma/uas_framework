from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone

class Penyewa(models.Model):
    nama = models.CharField(max_length=200)
    email = models.EmailField(blank=True, null=True)
    telepon = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nama

class Barang(models.Model):
    nama = models.CharField(max_length=200)
    kode = models.CharField(max_length=50, blank=True, unique=False)
    stok = models.PositiveIntegerField(default=1, validators=[MinValueValidator(0)])
    harga_sewa_per_hari = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nama

class Persewaan(models.Model):
    penyewa = models.ForeignKey(Penyewa, on_delete=models.CASCADE, related_name='persewaan')
    barang = models.ForeignKey(Barang, on_delete=models.CASCADE, related_name='persewaan')
    tanggal_pinjam = models.DateField(default=timezone.now)
    tanggal_kembali = models.DateField(blank=True, null=True)
    jumlah = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    total_harga = models.DecimalField(max_digits=14, decimal_places=2, blank=True, null=True)
    is_kembali = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        # jumlah * harga_sewa_per_hari * lama_hari
        if self.tanggal_kembali and self.tanggal_kembali > self.tanggal_pinjam:
            lama = (self.tanggal_kembali - self.tanggal_pinjam).days
        else:
            lama = 1
        self.total_harga = (self.jumlah or 1) * (self.barang.harga_sewa_per_hari or 0) * max(1, lama)

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.penyewa} - {self.barang} ({self.tanggal_pinjam}) {'[KEMBALI]' if self.is_kembali else '[BELUM KEMBALI]'}"