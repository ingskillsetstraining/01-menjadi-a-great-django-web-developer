# Berkas: tugas/views.py (Versi Rapi & DRY ala Arsitek)
from django.http import HttpResponse
from .models import Tugas

# 1. Simpan menu navigasi di satu tempat menggunakan Triple Quotes (""")
NAVIGASI = """
<nav>
    <a href='/'>Beranda</a> |
    <a href='/tentang/'>Tentang</a> |
    <a href='/statistik/'>Statistik</a> |
    <a href='/bantuan/'>Bantuan</a> |
    <a href='/kontak/'>Kontak</a>
</nav>
<hr>
"""

def daftar_tugas(request):
    semua_tugas = Tugas.objects.all()
    jumlah = semua_tugas.count()
    return HttpResponse(f"""
        {NAVIGASI}
        <h1>Selamat Datang di Aplikasi Task Manager!</h1>
        <p>Saat ini terdapat {jumlah} tugas tersimpan di database.</p>
    """)

def tentang_aplikasi(request):
    return HttpResponse(f"""
        {NAVIGASI}
        <h1>Tentang Aplikasi</h1>
        <p>Dibangun menggunakan Python & Django oleh Genius Bangsa.</p>
    """)

def statistik_tugas(request):
    selesai = Tugas.objects.filter(selesai=True).count()
    return HttpResponse(f"""
        {NAVIGASI}
        <h2>Statistik Tugas</h2>
        <p>Tugas selesai: {selesai}</p>
    """)

def bantuan(request):
    return HttpResponse(f"""
        {NAVIGASI}
        <h2>Apakah ada yang bisa kami bantu?</h2>
    """)

def kontak(request):
    return HttpResponse(f"""
        {NAVIGASI}
        <h2>Hubungi kami di nomor ini: 1234567890</h2>
    """)