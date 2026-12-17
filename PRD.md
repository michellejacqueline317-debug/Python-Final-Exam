# Product Requirements Document (PRD)
## Aplikasi Manajemen Perpustakaan & Peminjaman Buku (Python OOP + Git/GitHub)

---

## 1. Latar Belakang & Tujuan
User/siswa diminta oleh guru untuk membuat aplikasi menggunakan bahasa pemrograman (Python) dengan struktur proyek profesional (*Recommended Project Architecture*) serta mengelola dan membukanya melalui **GitHub menggunakan terminal Git Bash**. Guru menilai kode yang terlalu sederhana (hanya 1 file skrip biasa) kurang memenuhi standar, sehingga dibutuhkan aplikasi nyata yang menerapkan:
1. **Pemrograman Berorientasi Objek (OOP)** dengan pemisahan tanggung jawab (*Separation of Concerns*).
2. **Struktur Proyek Profesional**: memisahkan `models/`, `services/`, `ui/`, `tests/`, `main.py`, `README.md`, dan `requirements.txt`.
3. **Unit Testing** untuk memastikan logika bisnis berjalan benar.
4. **Version Control (Git & GitHub)** yang dioperasikan melalui **Git Bash**.

---

## 2. Penjelasan: "Buka GitHub Lewat Terminal Pakai Git Bash"
Maksud dari instruksi guru tersebut adalah:
- **GitHub** adalah tempat menyimpan kode proyek secara online (cloud repository).
- **Git Bash** adalah aplikasi terminal di Windows yang digunakan untuk menjalankan perintah `git` agar komputer kita bisa terhubung dengan GitHub.
- Alih-alih meng-upload file secara manual lewat browser (drag & drop), programmer menggunakan Git Bash untuk:
  1. `git init` / `git clone` (membuat atau mengunduh repositori dari GitHub ke laptop).
  2. `git status` (melihat file apa saja yang berubah).
  3. `git add .` (menyiapkan file untuk disimpan).
  4. `git commit -m "pesan"` (menyimpan perubahan dengan catatan).
  5. `git push -u origin main` (mengirim kode dari laptop ke GitHub).

---

## 3. Konsep Aplikasi yang Dipilih
**Nama Aplikasi:** Sistem Manajemen Perpustakaan & Peminjaman Buku (*Library Management System CLI*)  
**Platform:** Console / Terminal (CLI) menggunakan Python 3.x  
**Alasan Pemilihan:**
- Mudah dipahami oleh guru maupun siswa, namun memiliki kompleksitas yang cukup untuk menunjukkan arsitektur profesional.
- Memiliki lebih dari satu entitas/domain (`Book`, `Member`, `Loan`), sehingga folder `models/` dan `services/` terasa nyata dan tidak dibuat-buat.
- Mendukung penyimpanan data permanen (menggunakan file JSON lokal) sehingga data tidak hilang saat aplikasi ditutup.

---

## 4. Arsitektur Proyek (Sesuai Standar Referensi)
Struktur folder dan file dirancang mengikuti *Recommended Project Architecture*:

```text
library_app/
├── README.md                   # Penjelasan proyek, cara install, cara jalankan & panduan Git Bash
├── requirements.txt            # Daftar dependensi Python (misal: pytest)
├── main.py                     # Entry point utama untuk menjalankan aplikasi
├── data/                       # Penyimpanan data JSON (otomatis dibuat saat runtime)
├── src/                        # Source code utama
│   ├── __init__.py
│   ├── models/                 # Domain classes (representasi objek data)
│   │   ├── __init__.py
│   │   ├── book.py             # Class Book (id, title, author, stock)
│   │   ├── member.py           # Class Member (id, name, email)
│   │   └── loan.py             # Class Loan (id, book_id, member_id, status, tanggal)
│   ├── services/               # Business logic & koordinasi data
│   │   ├── __init__.py
│   │   └── library_service.py  # Logika tambah/cari/pinjam/kembalikan buku & simpan JSON
│   └── ui/                     # User interface (console menu & input/output)
│       ├── __init__.py
│       └── menu.py             # Tampilan menu interaktif CLI
└── tests/                      # Comprehensive unit tests
    ├── __init__.py
    ├── test_book.py            # Unit test untuk model Book
    ├── test_member.py          # Unit test untuk model Member
    └── test_library_service.py # Unit test untuk logika peminjaman & pengembalian
```

**Prinsip Utama:** *Separation of Concerns* — Logika bisnis (`services/`) dan struktur data (`models/`) dipisahkan sepenuhnya dari tampilan terminal (`ui/`).

---

## 5. Fitur Utama (Functional Requirements)

| ID | Fitur | Deskripsi |
|---|---|---|
| **FR-01** | Manajemen Buku | Tambah buku baru, lihat daftar semua buku, cari buku berdasarkan judul/penulis, dan cek ketersediaan stok. |
| **FR-02** | Manajemen Anggota | Daftarkan anggota baru perpustakaan dan lihat daftar anggota terdaftar. |
| **FR-03** | Peminjaman Buku | Anggota meminjam buku; sistem memvalidasi stok buku (`stock > 0`), mengurangi stok, dan mencatat transaksi peminjaman. |
| **FR-04** | Pengembalian Buku | Anggota mengembalikan buku; sistem mengubah status pinjaman menjadi `returned` dan menambah kembali stok buku. |
| **FR-05** | Riwayat Peminjaman | Menampilkan daftar peminjaman yang sedang aktif maupun yang sudah dikembalikan. |
| **FR-06** | Persistensi Data | Data buku, anggota, dan peminjaman otomatis disimpan dan dimuat dari file JSON di folder `data/`. |

---

## 6. Non-Functional Requirements
1. **Clean Code & OOP:** Menggunakan *class*, *method*, *type hints*, dan *docstring* yang rapi.
2. **Error Handling:** Input angka/menu yang salah dari pengguna tidak boleh membuat aplikasi *crash*.
3. **Automated Testing:** Semua fitur inti harus memiliki *unit test* di folder `tests/` dan lulus 100% saat dijalankan dengan `pytest` atau `python -m unittest`.
4. **GitHub Ready:** Dilengkapi `.gitignore` (mengabaikan `__pycache__/`, `.venv/`, dan file sementara) serta `README.md` yang berisi panduan lengkap menjalankan aplikasi dan perintah Git Bash.

---

## 7. Rencana Implementasi & Verifikasi
1. **Fase 1 (Setup):** Membuat struktur folder sesuai arsitektur, `requirements.txt`, dan `.gitignore`.
2. **Fase 2 (Models):** Implementasi `Book`, `Member`, dan `Loan` di `src/models/`.
3. **Fase 3 (Services):** Implementasi `LibraryService` di `src/services/` lengkap dengan penyimpanan JSON.
4. **Fase 4 (UI & Entry Point):** Implementasi menu CLI di `src/ui/menu.py` dan `main.py`.
5. **Fase 5 (Testing & Docs):** Menulis unit test di `tests/`, menjalankan test hingga semua lulus, serta melengkapi `README.md` (termasuk panduan Git Bash untuk siswa).
