# Berkas: config/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("tugas.urls")),  # Meneruskan seluruh rute beranda ke tugas/urls.py
]