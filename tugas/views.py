# Berkas: tugas/views.py
from django.shortcuts import render
from .models import Tugas

def daftar_tugas(request):
    semua_tugas = Tugas.objects.all().order_by("-dibuat_pada")
    context = {
        "judul_halaman": "Beranda - Catatan Tugas Harian",
        "semua_tugas": semua_tugas,
    }
    return render(request, "tugas/index.html", context)

def tentang_aplikasi(request):
    context = {"judul_halaman": "Tentang Aplikasi"}
    return render(request, "tugas/tentang.html", context)

def statistik_tugas(request):
    total = Tugas.objects.count()
    selesai = Tugas.objects.filter(selesai=True).count()
    context = {
        "judul_halaman": "Statistik Tugas",
        "total_tugas": total,
        "tugas_selesai": selesai,
        "tugas_belum": total - selesai,
    }
    return render(request, "tugas/statistik.html", context)

def bantuan(request):
    context = {"judul_halaman": "Pusat Bantuan"}
    return render(request, "tugas/bantuan.html", context)

def kontak(request):
    context = {"judul_halaman": "Hubungi Kami"}
    return render(request, "tugas/kontak.html", context)