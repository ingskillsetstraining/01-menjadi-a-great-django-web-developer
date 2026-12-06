# Berkas: tugas/views.py
from django.http import HttpResponse
from .models import Tugas

def daftar_tugas(request):
    """Fungsi View untuk menampilkan ringkasan daftar tugas dari database."""
    semua_tugas = Tugas.objects.all()
    jumlah = semua_tugas.count()
    return HttpResponse(f"<a href='/'>Beranda</a> | <a href='/tentang/'>Tentang</a> | <a href='/statistik/'>Statistik</a><h1>Selamat Datang di Aplikasi Task Manager!</h1><p>Saat ini terdapat {jumlah} tugas tersimpan di database.</p>")

def tentang_aplikasi(request):
    """Fungsi View untuk halaman informasi aplikasi."""
    return HttpResponse("<a href='/'>Beranda</a> | <a href='/tentang/'>Tentang</a> | <a href='/statistik/'>Statistik</a><h1>Tentang Aplikasi</h1><p>Dibangun menggunakan Python & Django oleh Genius Bangsa.</p>")

def statistik_tugas(request):
    selesai = Tugas.objects.filter(selesai=True).count()
    return HttpResponse(f"<a href='/'>Beranda</a> | <a href='/tentang/'>Tentang</a> | <a href='/statistik/'>Statistik</a><h2>Statistik Tugas</h2><p>Tugas selesai: {selesai}</p>")
