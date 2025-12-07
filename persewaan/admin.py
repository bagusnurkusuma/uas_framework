from django.contrib import admin
from .models import Penyewa, Barang, Persewaan


admin.site.register(Penyewa)
admin.site.register(Barang)
admin.site.register(Persewaan)