# Berkas: tugas/models.py
from django.db import models

class Tugas(models.Model):
    judul = models.CharField(max_length=200)
    deskripsi = models.TextField(blank=True)
    selesai = models.BooleanField(default=False)
    dibuat_pada = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        status = "Selesai" if self.selesai else "Belum Selesai"
        return f"{self.judul} [{status}]"
