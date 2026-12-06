# 01 - Menjadi a Great Django Web Developer

Repositori pendamping resmi untuk mempraktikkan seluruh konsep dari buku:
**"Pelajari Python Secukupnya untuk Memulai Django"** — *Disusun oleh I Nyoman Gurnitha (Content Strategist)*.

> **Catatan Penamaan Seri Proyek:**
> Awalan **`01-`** pada nama repositori ini menandakan bahwa proyek **Catatan Tugas Harian (*Task Manager*)** ini merupakan bagian pertama dari rangkaian seri pembelajaran berkelanjutan menuju penguasaan penuh *framework* Django. Di dalam buku, folder kerja lokal dinamai `proyek_task_manager`—keduanya memiliki struktur dan isi kode yang **100% sama**.

---

## 🎯 Tentang Proyek Ini

Proyek ini adalah **aplikasi web transisi (Bab 8)** yang membuktikan bagaimana bekal fundamental Python (Bab 1–7) menyatu menjadi sebuah aplikasi web fungsional berbasis *database* dengan arsitektur **MVT (*Model - View - Template*)** dan prinsip **DRY (*Don't Repeat Yourself*)**:

* **Database & ORM (`models.py`):** Menggunakan konsep OOP (`Class`, pewarisan `models.Model`, dan metode `__str__`).
* **Rute & Logika Halaman (`urls.py` & `views.py`):** Menggunakan fungsi (`def`), percabangan (`if request.method == "POST"`), dan impor modular (`import`).
* **Arsitektur Template DRY (`base.html`, `navbar.html`, & `{% extends %}`):** Menghilangkan duplikasi kode navigasi antar-halaman menggunakan *Template Inheritance* dan *Component Inclusion* (`{% include %}`).
* **Operasi CRUD Penuh:** Menambah tugas baru (*Create*), menampilkan daftar & statistik (*Read*), menandai tugas selesai/belum selesai (*Update*), serta menghapus tugas (*Delete*).

---

## 🔍 Cara Belajar Efektif Menggunakan Repositori Ini

Repositori ini dirancang khusus agar mudah diikuti oleh pemula langkah demi langkah:

1. **Baca Berkas [`jurnal.md`](jurnal.md):** Berkas tersebut mencatat kronologi **29 langkah kecil** pembangunan proyek dari awal hingga selesai, lengkap dengan daftar berkas yang baru dibuat (`new file`) maupun diubah (`modified`).
2. **Manfaatkan Tab *Commits* di GitHub:** Klik menu **Commits** pada halaman repositori ini untuk melihat perubahan baris demi baris di setiap tahap (latar belakang **hijau** untuk kode yang ditambahkan, dan **merah** untuk kode yang diganti).

---

## 💻 Panduan Menjalankan Proyek di Komputer Lokal (Windows 10)

Ikuti langkah-langkah berikut di **Command Prompt (CMD)** untuk menjalankan aplikasi ini di komputer Anda:

### 1. Kloning Repositori & Masuk ke Folder Proyek
```batch
git clone https://github.com
cd 01-menjadi-a-great-django-web-developer
```

### 2. Buat dan Aktifkan *Virtual Environment* (`venv`)
```batch
python -m venv venv
venv\Scripts\activate
```

### 3. Pasang Django
```batch
pip install django
```

### 4. Jalankan Migrasi Database & Buat Akun Admin
```batch
python manage.py migrate
python manage.py createsuperuser
```

### 5. Nyalakan Server Pengembangan Lokal
```batch
python manage.py runserver
```

Buka peramban (*browser*) Anda dan akses:
* **Halaman Aplikasi Utama:** `http://127.0.0`
* **Panel Django Admin:** `http://127.0.0`

---

## 📂 Struktur Utama Proyek

```text
01-menjadi-a-great-django-web-developer/
├── config/                 # Pusat pengaturan proyek (settings.py & urls.py)
├── tugas/                  # Aplikasi utama pengelola catatan tugas
│   ├── migrations/         # Riwayat migrasi tabel database
│   ├── templates/
│   │   └── tugas/          # Template HTML (base.html, navbar.html, index.html, dll.)
│   ├── admin.py            # Pendaftaran model ke Django Admin
│   ├── models.py           # Definisi tabel Tugas (OOP)
│   ├── urls.py             # Peta rute URL aplikasi tugas
│   └── views.py            # Logika CRUD & tampilan halaman
├── .gitignore              # Daftar berkas/folder yang diabaikan Git
├── jurnal.md               # Catatan kronologis 29 langkah pengembangan
├── manage.py               # Utilitas perintah utama Django
└── README.md               # Dokumentasi utama repositori
```

---

## 🤝 Misi Sosial Pendidikan — Genius Bangsa

Buku dan repositori ini merupakan bagian dari gerakan literasi keterampilan teknologi tinggi (*High Skills*) bagi **Genius Bangsa**. Sebesar **50% dari hasil penjualan buku** disumbangkan secara langsung untuk membantu biaya pendidikan anak-anak dari keluarga kurang mampu agar tetap dapat bersekolah.
