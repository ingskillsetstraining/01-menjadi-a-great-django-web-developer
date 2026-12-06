# Berkas: tugas/views.py
from django.shortcuts import render
from .models import Tugas


# Berkas: tugas/views.py (Tahap 2: Menambahkan fitur UPDATE)
from django.shortcuts import render, redirect, get_object_or_404
from .models import Tugas

def daftar_tugas(request):
    if request.method == "POST":
        judul_input = request.POST.get("judul", "").strip()
        deskripsi_input = request.POST.get("deskripsi", "").strip()

        if judul_input != "":
            Tugas.objects.create(
                judul=judul_input,
                deskripsi=deskripsi_input
            )
        return redirect("daftar_tugas")

    semua_tugas = Tugas.objects.all().order_by("-dibuat_pada")
    context = {
        "judul_halaman": "Beranda - Catatan Tugas Harian",
        "semua_tugas": semua_tugas,
    }
    return render(request, "tugas/index.html", context)

def ubah_status_tugas(request, tugas_id):
    """Membalikkan status selesai/belum selesai pada satu tugas (UPDATE)."""
    tugas = get_object_or_404(Tugas, id=tugas_id)
    tugas.selesai = not tugas.selesai
    tugas.save()
    return redirect("daftar_tugas")

def hapus_tugas(request, tugas_id):
    """Menghapus satu tugas dari database (DELETE)."""
    tugas = get_object_or_404(Tugas, id=tugas_id)
    tugas.delete()
    return redirect("daftar_tugas")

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