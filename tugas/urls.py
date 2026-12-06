# Berkas: tugas/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.daftar_tugas, name="daftar_tugas"),
    path("ubah-status/<int:tugas_id>/", views.ubah_status_tugas, name="ubah_status_tugas"),
    path("hapus/<int:tugas_id>/", views.hapus_tugas, name="hapus_tugas"),
    path("tentang/", views.tentang_aplikasi, name="tentang_aplikasi"),
    path("statistik/", views.statistik_tugas, name="statistik_tugas"),
    path("bantuan/", views.bantuan, name="bantuan"),
    path("kontak/", views.kontak, name="kontak"),
]