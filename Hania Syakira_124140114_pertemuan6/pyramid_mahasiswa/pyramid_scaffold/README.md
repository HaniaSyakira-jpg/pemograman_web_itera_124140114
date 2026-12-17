# LAPORAN PRAKTIKUM 6
## Implementasi REST API Mahasiswa Menggunakan Python Pyramid dan PostgreSQL

### 1. Identitas Praktikum

- **Nama:** Hania Syakira
- **NIM:** 124140114
- **Mata Kuliah:** Pemrograman Web
- **Judul Praktikum:** Python Pyramid dan PostgreSQL

---

### 2. Deskripsi Praktikum

Praktikum ini bertujuan untuk membangun aplikasi REST API sederhana menggunakan framework Python Pyramid yang terintegrasi dengan database PostgreSQL. Aplikasi yang dibuat merupakan sistem pengelolaan data mahasiswa yang mendukung operasi CRUD (Create, Read, Update, Delete), validasi data, serta penanganan kesalahan melalui respons HTTP.

### 3. Persiapan Lingkungan

Perangkat dan teknologi yang digunakan dalam praktikum ini:

- Python 3.13.14
- PostgreSQL 18.7
- Visual Studio Code
- Python Pyramid 2.1
- SQLAlchemy
- Alembic
- psycopg2-binary
- PowerShell

Database yang digunakan:

| Konfigurasi | Nilai |
|---|---|
| Database | `pyramid_mahasiswa` |
| Username | `pyramid_user` |
| Password | `pyramid_pass` |
| Host | `localhost` |
| Port | `5432` |

### 4. Langkah-Langkah Praktikum

#### Tahap 0 – Persiapan Lingkungan

Melakukan pemeriksaan instalasi Python dan PostgreSQL serta mempersiapkan direktori kerja untuk proyek praktikum.

Perintah pemeriksaan:

```powershell
python --version
psql --version
```

#### Tahap 1 – Membuat Virtual Environment

Membuat lingkungan virtual Python agar dependensi proyek terpisah dari instalasi Python utama.

```powershell
python -m venv venv
```

Mengaktifkan virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

#### Tahap 2 – Instalasi Dependensi

Menginstal berbagai library yang diperlukan untuk membangun aplikasi Pyramid dan menghubungkannya dengan PostgreSQL.

Library yang digunakan antara lain:

- Cookiecutter
- Pyramid
- pyramid_debugtoolbar
- waitress
- pyramid_jinja2
- SQLAlchemy
- Alembic
- pytest
- WebTest
- psycopg2-binary

#### Tahap 3 – Membuat Project Pyramid

Membuat proyek menggunakan Cookiecutter dengan template Pyramid.

Proyek yang dihasilkan memiliki nama `pyramid_scaffold`. Selanjutnya dilakukan instalasi proyek dalam mode editable agar perubahan kode dapat langsung diterapkan.

```powershell
pip install -e .
```

#### Tahap 4 – Konfigurasi Database PostgreSQL

Membuat database dan pengguna PostgreSQL untuk aplikasi.

Konfigurasi koneksi database pada file `development.ini`:

```ini
sqlalchemy.url = postgresql+psycopg2://pyramid_user:pyramid_pass@localhost:5432/pyramid_mahasiswa
```

Setelah konfigurasi selesai, aplikasi dijalankan menggunakan perintah:

```powershell
pserve development.ini --reload
```

Aplikasi dapat diakses melalui:

```text
http://127.0.0.1:6543
```

#### Tahap 5 – Membuat Model Mahasiswa dan Migrasi Database

Membuat model `Mahasiswa` pada file `models/mahasiswa.py` dengan atribut:

- id
- nim
- nama
- jurusan
- tanggal_lahir
- alamat

Model tersebut digunakan untuk merepresentasikan tabel mahasiswa pada PostgreSQL.

Selanjutnya dilakukan migrasi database menggunakan Alembic agar struktur tabel dapat dibuat dan diperbarui sesuai model.

Data awal juga ditambahkan melalui proses seeding menggunakan file `scripts/initialize_db.py`.

#### Tahap 6 – Membuat Views dan Fungsi CRUD

Membuat file `views/mahasiswa.py` yang berisi fungsi untuk mengelola data mahasiswa.

Fungsi yang dibuat meliputi:

- **READ ALL:** Mengambil seluruh data mahasiswa.
- **READ ONE:** Mengambil data mahasiswa berdasarkan ID.
- **CREATE:** Menambahkan data mahasiswa.
- **UPDATE:** Memperbarui data mahasiswa.
- **DELETE:** Menghapus data mahasiswa.

Selain itu, ditambahkan validasi untuk memastikan field wajib diisi dan format tanggal sesuai dengan ketentuan.

#### Tahap 7 – Konfigurasi Routes REST API

Melakukan konfigurasi URL Dispatch pada file `routes.py` untuk menghubungkan endpoint REST API dengan fungsi Views.

Endpoint yang digunakan:

| HTTP Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/mahasiswa` | Mengambil seluruh data |
| GET | `/api/mahasiswa/{id}` | Mengambil data berdasarkan ID |
| POST | `/api/mahasiswa` | Menambahkan data |
| PUT | `/api/mahasiswa/{id}` | Memperbarui data |
| DELETE | `/api/mahasiswa/{id}` | Menghapus data |

#### Tahap 8 – Pengujian REST API

Melakukan pengujian seluruh endpoint menggunakan PowerShell dengan perintah `Invoke-RestMethod`.

Pengujian yang dilakukan:

1. **GET All:** Mengambil seluruh data mahasiswa.
2. **GET One:** Mengambil data mahasiswa berdasarkan ID.
3. **POST:** Menambahkan data mahasiswa baru.
4. **Validation:** Menguji respons ketika field wajib tidak diisi.
5. **PUT:** Memperbarui data mahasiswa.
6. **DELETE:** Menghapus data mahasiswa.
7. **Not Found:** Menguji respons ketika data dengan ID tertentu tidak ditemukan.

Hasil pengujian menunjukkan bahwa seluruh operasi berhasil dijalankan. Validasi input menghasilkan respons HTTP 400 Bad Request, sedangkan data yang tidak ditemukan menghasilkan respons HTTP 404 Not Found.

---

### 5. Struktur Project

Struktur utama proyek yang dibuat:

```text
pyramid_scaffold/
│
├── pyramid_scaffold/
│   ├── models/
│   │   ├── __init__.py
│   │   └── mahasiswa.py
│   │
│   ├── scripts/
│   │   └── initialize_db.py
│   │
│   ├── views/
│   │   └── mahasiswa.py
│   │
│   ├── routes.py
│   └── __init__.py
│
├── development.ini
├── production.ini
├── setup.py
└── README.md
```

### 6. Hasil Pengujian

Berdasarkan pengujian yang telah dilakukan, diperoleh hasil sebagai berikut:

| No. | Pengujian | Hasil |
|---|---|---|
| 1 | GET seluruh mahasiswa | Berhasil |
| 2 | GET mahasiswa berdasarkan ID | Berhasil |
| 3 | POST data mahasiswa | Berhasil |
| 4 | Validasi field wajib | Berhasil |
| 5 | PUT data mahasiswa | Berhasil |
| 6 | DELETE data mahasiswa | Berhasil |
| 7 | Pengujian data tidak ditemukan | Berhasil |

**Dokumentasi Screenshot:**

Tambahkan screenshot hasil setiap pengujian pada bagian ini sebagai bukti bahwa endpoint REST API telah berjalan sesuai fungsinya.

### 7. Kesimpulan

Berdasarkan praktikum yang telah dilakukan, aplikasi REST API Mahasiswa berhasil dibangun menggunakan Python Pyramid dan PostgreSQL. Aplikasi mampu menjalankan operasi CRUD, melakukan validasi data, serta menangani kondisi ketika data tidak ditemukan. Seluruh endpoint yang diuji memberikan respons sesuai dengan fungsi dan metode HTTP yang digunakan.