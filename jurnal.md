# 01-menjadi-a-great-django-web-developer
Mempraktikan teori buku "Pelajari Python Secukupnya untuk Django"


#### 1. Inisial komit setelah mendownload file proyek dari Github

        modified:   .gitignore
        new file:   jurnal.md

#### 2. Menginisiasi proyek

        new file:   config/__init__.py
        new file:   config/asgi.py
        new file:   config/settings.py
        new file:   config/urls.py
        new file:   config/wsgi.py
        new file:   manage.py

#### 3. Membuat aplikasi 'tugas'

        modified:   jurnal.md
        new file:   tugas/__init__.py
        new file:   tugas/admin.py
        new file:   tugas/apps.py
        new file:   tugas/migrations/__init__.py
        new file:   tugas/models.py
        new file:   tugas/tests.py
        new file:   tugas/views.py

#### 4. Mendaftarkan Aplikasi tugas di settings.py

        modified:   config/settings.py
        modified:   jurnal.md

#### 5. Membuat model 'tugas' dan menjalankan migrasi

        new file:   tugas/migrations/0001_initial.py
        modified:   tugas/models.py

#### 6. Mendaftarkan Model Tugas ke Panel Django Admin

        modified:   jurnal.md
        modified:   tugas/admin.py

#### 7. Membuat view: daftar_tugas dan tentang_aplikasi

        modified:   jurnal.md
        modified:   tugas/views.py

#### 8. Membuat Berkas Rute Modular tugas/urls.py

        modified:   jurnal.md
        new file:   tugas/urls.py

#### 9. Menghubungkan tugas/urls.py ke Pusat Proyek (config/urls.py)

        modified:   config/urls.py
        modified:   jurnal.md

#### 10. Menambahkan links pada views

        modified:   tugas/urls.py
        modified:   tugas/views.py

#### 11. Membuat views dan urls untuk bantuan dan kontak

        modified:   jurnal.md
        modified:   tugas/urls.py
        modified:   tugas/views.py

#### 12. Merapikan Kode Panjang & Menerapkan Prinsip DRY

        modified:   jurnal.md
        modified:   tugas/views.py

#### 13. Menyiapkan Struktur Folder tugas/templates/tugas/ dengan membuat 4 file baru

        new file:   tugas/templates/tugas/bantuan.html
        new file:   tugas/templates/tugas/index.html
        new file:   tugas/templates/tugas/kontak.html
        new file:   tugas/templates/tugas/statistik.html
        new file:   tugas/templates/tugas/tentang.html

#### 14. Memperbarui tugas/views.py dan tugas/urls.py

        modified:   jurnal.md
        modified:   tugas/views.py

#### 15. Menulis Berkas Halaman Utama: tugas/templates/tugas/index.html

        modified:   jurnal.md
        modified:   tugas/templates/tugas/index.html

#### 16. Menulis Berkas Halaman tugas/templates/tugas/tentang.html

        modified:   jurnal.md
        modified:   tugas/templates/tugas/tentang.html

#### 17. Menulis Berkas Halaman tugas/templates/tugas/statistik.html

        modified:   jurnal.md
        modified:   tugas/templates/tugas/statistik.html

#### 18. Menulis Berkas Halaman tugas/templates/tugas/bantuan.html

        modified:   jurnal.md
        modified:   tugas/templates/tugas/bantuan.html

#### 19. Menulis Berkas Halaman tugas/templates/tugas/kontak.html

        modified:   jurnal.md
        modified:   tugas/templates/tugas/kontak.html

#### 20. Membuat Komponen Navigasi Terpisah: tugas/templates/tugas/navbar.html 

        modified:   jurnal.md
        new file:   tugas/templates/tugas/navbar.html

#### 21. Membuat Kerangka Induk: tugas/templates/tugas/base.html

        modified:   jurnal.md
        new file:   tugas/templates/tugas/base.html

#### 22. Pembaruan tugas/templates/tugas/index.html

        modified:   jurnal.md
        modified:   tugas/templates/tugas/index.html

#### 23. Pembaruan tugas/templates/tugas/tentang.html

        modified:   jurnal.md
        modified:   tugas/templates/tugas/tentang.html

#### 24. Pembaruan tugas/templates/tugas/bantuan.html

        modified:   jurnal.md
        modified:   tugas/templates/tugas/bantuan.html

#### 25. Pembaruan tugas/templates/tugas/kontak.html

        modified:   jurnal.md
        modified:   tugas/templates/tugas/kontak.html

#### 26. Tambahkan satu tautan baru menuju panel admin

        modified:   jurnal.md
        modified:   tugas/templates/tugas/navbar.html

## OPERASI CRUD

#### 27. Operasi CRUD: Create tugas

        modified:   jurnal.md
        modified:   tugas/templates/tugas/base.html
        modified:   tugas/templates/tugas/index.html
        modified:   tugas/views.py

#### 28. Operasi CRUD: Update tugas

        modified:   jurnal.md
        modified:   tugas/templates/tugas/index.html
        modified:   tugas/urls.py
        modified:   tugas/views.py

#### 29. Operasi CRUD: Delete tugas

        modified:   tugas/templates/tugas/index.html
        modified:   tugas/urls.py
        modified:   tugas/views.py

#### 30. House keeping: Memperbarui isi file README.md

        modified:   README.md
        modified:   jurnal.md