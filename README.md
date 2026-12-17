# Sistem Manajemen Perpustakaan & Peminjaman Buku (Python OOP)

Aplikasi CLI berbasis Python dengan arsitektur profesional (*Separation of Concerns*): memisahkan `models/`, `services/`, `ui/`, dan `tests/`.

## Struktur Proyek

```text
├── README.md
├── requirements.txt
├── main.py
├── src/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── book.py
│   │   ├── member.py
│   │   └── loan.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── library_service.py
│   └── ui/
│       ├── __init__.py
│       └── menu.py
└── tests/
    ├── __init__.py
    ├── test_book.py
    ├── test_member.py
    └── test_library_service.py
```

## Cara Menjalankan Aplikasi

1. Pastikan Python 3.8+ sudah terpasang.
2. Buka terminal (Git Bash / CMD / PowerShell) di folder proyek ini.
3. Jalankan aplikasi:
   ```bash
   python main.py
   ```
4. Jalankan unit test:
   ```bash
   python -m unittest discover -s tests -v
   ```

---

## Panduan Upload & Buka GitHub Lewat Terminal (Git Bash)

Maksud guru **"buka GitHub lewat terminal pakai Git Bash"** adalah mengelola kode proyek dari komputer ke GitHub menggunakan perintah `git` di aplikasi **Git Bash** (bukan upload manual lewat browser).

### 1. Buat Repository Baru di GitHub
1. Login ke [github.com](https://github.com).
2. Klik tombol **+** di kanan atas → **New repository**.
3. Isi nama repository (misal: `aplikasi-perpustakaan-python`), lalu klik **Create repository**.
4. Salin URL repository (contoh: `https://github.com/username/aplikasi-perpustakaan-python.git`).

### 2. Upload Proyek dari Laptop ke GitHub via Git Bash
1. Klik kanan di dalam folder proyek ini → pilih **Open Git Bash here**.
2. Jalankan perintah berikut satu per satu:
   ```bash
   # Inisialisasi git di folder proyek
   git init

   # Tambahkan semua file ke staging
   git add .

   # Simpan perubahan (commit)
   git commit -m "Initial commit: Aplikasi Manajemen Perpustakaan Python OOP"

   # Ubah nama branch utama menjadi main
   git branch -M main

   # Hubungkan dengan repository GitHub kamu (ganti URL dengan URL repo kamu)
   git remote add origin https://github.com/username/aplikasi-perpustakaan-python.git

   # Upload (push) ke GitHub
   git push -u origin main
   ```

### 3. Cara Mengunduh (Clone) Repository GitHub di Komputer Lain
Jika guru atau kamu ingin membuka proyek dari GitHub lewat Git Bash di komputer lain:
```bash
git clone https://github.com/username/aplikasi-perpustakaan-python.git
cd aplikasi-perpustakaan-python
python main.py
```
