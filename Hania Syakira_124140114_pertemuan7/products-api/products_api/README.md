# PRODUCTS API
## Praktikum Pemrograman Web – Pertemuan 7

**Nama:** Hania Syakira  
**Program Studi:** Teknik Informatika  
**Institut:** Institut Teknologi Sumatera  
**Praktikum:** Products API dan Pengembangan User & Order API

---

## Deskripsi Proyek

Products API merupakan aplikasi backend berbasis REST API yang dikembangkan menggunakan Python dan Pyramid Framework. Aplikasi ini digunakan untuk mengelola data produk melalui operasi CRUD (Create, Read, Update, Delete) dengan PostgreSQL sebagai sistem manajemen basis data.

Pada pengembangan tugas praktikum, aplikasi diperluas dengan penambahan fitur pengelolaan User dan Order. Kedua model tersebut memiliki relasi menggunakan Foreign Key dan relationship pada SQLAlchemy sehingga data pesanan dapat dikaitkan dengan pengguna yang membuatnya.

Proyek ini menggunakan SQLAlchemy untuk pengelolaan database, Marshmallow untuk validasi dan serialisasi data, Alembic untuk migrasi database, serta Pytest untuk pengujian otomatis.

## Teknologi yang Digunakan

- Python 3.13
- Pyramid Framework
- SQLAlchemy
- PostgreSQL
- psycopg2-binary
- Marshmallow
- Alembic
- Pytest
- Waitress

## Struktur Proyek

```text
products_api/
├── .env
├── development.ini
├── testing.ini
├── pyproject.toml
├── README.md
├── products_api/
│   ├── alembic/
│   │   └── versions/
│   ├── models/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── meta.py
│   │   ├── product.py
│   │   ├── user.py
│   │   └── order.py
│   ├── schemas/
│   │   ├── product.py
│   │   ├── user.py
│   │   └── order.py
│   ├── services/
│   │   ├── product.py
│   │   ├── user.py
│   │   └── order.py
│   ├── scripts/
│   │   └── initialize_db.py
│   ├── views/
│   │   ├── default.py
│   │   ├── product.py
│   │   ├── user.py
│   │   ├── order.py
│   │   └── cors.py
│   ├── __init__.py
│   └── routes.py
├── tests/
│   ├── test_products.py
│   ├── test_views.py
│   ├── test_functional.py
│   └── test_user_order_api.py
└── venv/
```

---

# BAGIAN I – TUGAS AWAL PRODUCTS API

## Langkah 1 – Persiapan Lingkungan dan Instalasi

Pada tahap pertama dilakukan persiapan lingkungan pengembangan menggunakan Python dan virtual environment.

Kegiatan yang dilakukan:
- Membuat proyek menggunakan Pyramid Framework.
- Membuat dan mengaktifkan virtual environment.
- Menginstal Pyramid dan dependensi yang diperlukan.
- Menginstal SQLAlchemy, psycopg2-binary, Marshmallow, dan Pytest.
- Melakukan instalasi proyek dalam mode editable.

## Langkah 2 – Konfigurasi Database

Pada tahap ini dilakukan konfigurasi koneksi aplikasi dengan PostgreSQL.

Kegiatan yang dilakukan:
- Membuat database `products_api_db`.
- Membuat user database `products_api_user`.
- Mengatur koneksi database melalui file `.env`.
- Mengatur konfigurasi database pada aplikasi Pyramid.
- Menyesuaikan konfigurasi Alembic agar dapat menggunakan database PostgreSQL untuk development dan SQLite untuk testing.
- Menambahkan konfigurasi JSON dan CORS pada aplikasi.

## Langkah 3 – Membuat Model Database

Pada tahap ini dibuat model Product menggunakan SQLAlchemy sebagai representasi tabel produk dalam database.

Model Product memiliki beberapa atribut:
- `id`: Identitas produk sebagai primary key.
- `name`: Nama produk.
- `description`: Deskripsi produk.
- `price`: Harga produk.
- `sku`: Kode unik produk.
- `is_active`: Status aktif produk.
- `created_at`: Waktu pembuatan data.
- `updated_at`: Waktu pembaruan data.

Selain itu, dibuat BaseModel untuk mengatur ID otomatis dan timestamp.

## Langkah 4 – Migrasi Database dan Seeding Data

Pada tahap ini dilakukan pembuatan tabel database menggunakan Alembic.

Kegiatan yang dilakukan:
- Membuat migration dengan perintah autogenerate.
- Menjalankan migrasi menggunakan `alembic upgrade head`.
- Memastikan tabel `products` berhasil dibuat di PostgreSQL.
- Membuat script `initialize_db.py` untuk memasukkan data awal.
- Menambahkan data awal Laptop Premium dan Smartphone Pro.
- Memastikan proses seeding tidak memasukkan data yang sama berulang kali.

## Langkah 5 – Membuat Schema dengan Marshmallow

Pada tahap ini dibuat schema untuk mengatur validasi dan serialisasi data produk.

Schema yang dibuat:
- `ProductSchema`: Mengatur struktur data produk.
- `ProductCreateSchema`: Mengatur validasi data produk baru.
- `ProductUpdateSchema`: Mengatur validasi data saat produk diperbarui.

Validasi meliputi panjang nama, harga minimum, panjang SKU, serta tipe data setiap atribut.

## Langkah 6 – Membuat Service Layer

Pada tahap ini dibuat `ProductService` untuk memisahkan proses pengelolaan data dari bagian view.

Fungsi yang dibuat:
- `get_all_products()`: Mengambil seluruh produk aktif.
- `get_product_by_id()`: Mengambil produk berdasarkan ID.
- `get_product_by_sku()`: Mengambil produk berdasarkan SKU.
- `create_product()`: Menambahkan produk baru.
- `update_product()`: Memperbarui data produk.
- `delete_product()`: Menghapus produk secara soft delete dengan mengubah status `is_active` menjadi False.

## Langkah 7 – Membuat API Endpoints dan CORS

Pada tahap ini dibuat endpoint REST API menggunakan Pyramid Framework.

Endpoint yang tersedia:

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/v1/products` | Mengambil seluruh produk aktif |
| POST | `/api/v1/products` | Menambahkan produk baru |
| GET | `/api/v1/products/{id}` | Mengambil produk berdasarkan ID |
| PUT | `/api/v1/products/{id}` | Memperbarui produk |
| DELETE | `/api/v1/products/{id}` | Menghapus produk secara soft delete |

Selain itu, ditambahkan konfigurasi CORS untuk mendukung akses lintas origin dan penanganan request OPTIONS.

## Langkah 8 – Pengujian API dan Unit Testing

Pada tahap terakhir dilakukan pengujian aplikasi untuk memastikan seluruh fitur berjalan dengan baik.

Pengujian API yang dilakukan:

1. **GET:** Mengambil daftar produk dari database.
2. **POST:** Menambahkan produk baru dengan nama New Product dan SKU NP1234.
3. **PUT:** Memperbarui nama dan harga produk dengan ID 1.
4. **DELETE:** Menghapus produk dengan ID 1 secara soft delete.
5. **Validasi SKU:** Menguji penambahan produk dengan SKU NP1234 yang sudah digunakan. API memberikan respons HTTP 400 dengan pesan bahwa SKU sudah terdaftar.

Pengujian dilakukan menggunakan PowerShell `Invoke-RestMethod`.

Selanjutnya dibuat file `tests/test_products.py` untuk menguji model Product menggunakan Pytest.

Perintah pengujian:

```bash
pytest tests/test_products.py -v
```

Hasil pengujian model:

```text
1 passed
```

---

# BAGIAN II – TUGAS PRAKTIKUM PENGEMBANGAN USER & ORDER API

## 1. Deskripsi Tugas

Pada tugas praktikum ini dilakukan pengembangan lanjutan terhadap aplikasi Products API dengan menambahkan dua model baru, yaitu User dan Order.

Pengembangan ini bertujuan untuk menerapkan hubungan antar-model menggunakan SQLAlchemy, membangun endpoint CRUD, menerapkan validasi menggunakan Marshmallow, serta melakukan pengujian otomatis menggunakan Pytest.

## 2. Implementasi Model User dan Order

Dibuat dua model baru menggunakan SQLAlchemy, yaitu:

**a. Model User**

Model User digunakan untuk menyimpan informasi pengguna dengan atribut:
- `id`: Identitas pengguna sebagai primary key.
- `name`: Nama pengguna.
- `email`: Alamat email pengguna yang bersifat unik.
- `created_at`: Waktu pembuatan data.
- `updated_at`: Waktu pembaruan data.

**b. Model Order**

Model Order digunakan untuk menyimpan informasi pesanan dengan atribut:
- `id`: Identitas pesanan sebagai primary key.
- `user_id`: Foreign Key yang menghubungkan pesanan dengan pengguna.
- `product_name`: Nama produk yang dipesan.
- `quantity`: Jumlah produk yang dipesan.
- `total_price`: Total harga pesanan.
- `status`: Status pesanan.
- `created_at`: Waktu pembuatan data.
- `updated_at`: Waktu pembaruan data.

## 3. Implementasi Relasi Model

Model User dan Order dihubungkan menggunakan relasi one-to-many.

Artinya, satu User dapat memiliki banyak Order, sedangkan setiap Order hanya dimiliki oleh satu User.

Relasi diterapkan menggunakan:
- `ForeignKey('users.id')` pada model Order.
- `relationship()` pada model User dan Order.
- `back_populates` untuk menghubungkan kedua model.

Dengan relasi tersebut, setiap pesanan dapat dikaitkan dengan pengguna yang terdaftar di dalam database.

## 4. Implementasi Schema dan Validasi

Pada tahap ini dibuat schema menggunakan Marshmallow untuk melakukan validasi dan serialisasi data.

Schema yang dibuat:
- `UserSchema`
- `UserCreateSchema`
- `UserUpdateSchema`
- `OrderSchema`
- `OrderCreateSchema`
- `OrderUpdateSchema`

Validasi yang diterapkan meliputi:
- Nama pengguna wajib diisi.
- Email pengguna wajib diisi dan tidak boleh duplikat.
- Jumlah pesanan minimal 1.
- Total harga harus bernilai positif.
- Status pesanan harus sesuai pilihan yang tersedia, yaitu `pending`, `processing`, `completed`, atau `cancelled`.
- `user_id` pada pesanan harus mengacu pada User yang tersedia.

Validasi dilakukan agar data yang masuk ke database sesuai dengan ketentuan aplikasi.

## 5. Implementasi Service Layer

Dibuat service layer untuk memisahkan proses pengelolaan data User dan Order dari bagian view.

**UserService** memiliki fungsi:
- `get_all()`: Mengambil seluruh data pengguna.
- `get_by_id()`: Mengambil pengguna berdasarkan ID.
- `get_by_email()`: Memeriksa pengguna berdasarkan email.
- `create()`: Menambahkan pengguna baru.
- `update()`: Memperbarui data pengguna.
- `delete()`: Menghapus pengguna.

**OrderService** memiliki fungsi:
- `get_all()`: Mengambil seluruh data pesanan.
- `get_by_id()`: Mengambil pesanan berdasarkan ID.
- `get_by_user()`: Mengambil pesanan berdasarkan pengguna.
- `create()`: Menambahkan pesanan baru.
- `update()`: Memperbarui data pesanan.
- `delete()`: Menghapus pesanan.

## 6. Implementasi API Endpoints User dan Order

Dibuat endpoint REST API untuk mengelola data User dan Order.

**Endpoint User**

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/v1/users` | Mengambil seluruh pengguna |
| POST | `/api/v1/users` | Menambahkan pengguna |
| GET | `/api/v1/users/{id}` | Mengambil pengguna berdasarkan ID |
| PUT | `/api/v1/users/{id}` | Memperbarui data pengguna |
| DELETE | `/api/v1/users/{id}` | Menghapus pengguna |

**Endpoint Order**

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/v1/orders` | Mengambil seluruh pesanan |
| POST | `/api/v1/orders` | Menambahkan pesanan |
| GET | `/api/v1/orders/{id}` | Mengambil pesanan berdasarkan ID |
| PUT | `/api/v1/orders/{id}` | Memperbarui data pesanan |
| DELETE | `/api/v1/orders/{id}` | Menghapus pesanan |

Endpoint tersebut digunakan untuk menjalankan operasi CRUD pada masing-masing model.

## 7. Migrasi Database

Setelah model User dan Order dibuat, dilakukan pembaruan struktur database menggunakan Alembic.

Kegiatan yang dilakukan:
- Membuat migration baru untuk model User dan Order.
- Menambahkan tabel `users` dan `orders`.
- Menambahkan Foreign Key pada kolom `user_id` di tabel orders.
- Menjalankan migrasi menggunakan `alembic upgrade head`.
- Memastikan tabel dan relasi berhasil diterapkan pada database.

## 8. Pengujian User dan Order API

Pengujian dilakukan menggunakan Pytest untuk memastikan endpoint dan validasi berjalan sesuai harapan.

Pengujian yang dilakukan meliputi:

1. **Create User:** Menguji proses penambahan pengguna melalui endpoint User.
2. **Invalid Order:** Menguji validasi pesanan dengan quantity bernilai 0.
3. **Create Order:** Menguji penambahan pesanan dengan `user_id` yang mengacu pada pengguna yang valid.

Hasil pengujian khusus User dan Order:

```text
tests/test_user_order_api.py::test_create_user_endpoint PASSED
tests/test_user_order_api.py::test_create_order_invalid_quantity PASSED
tests/test_user_order_api.py::test_create_order_endpoint PASSED

3 passed
```

Hasil tersebut menunjukkan bahwa proses pembuatan User, validasi quantity, serta pembuatan Order dengan relasi User berhasil diuji.

---

# CARA MENJALANKAN APLIKASI

## 1. Mengaktifkan Virtual Environment

Windows PowerShell:

```powershell
..\venv\Scripts\Activate.ps1
```

## 2. Menjalankan Server

```powershell
pserve development.ini
```

Server berjalan pada alamat:

```text
http://localhost:6543
```

## 3. Mengakses Endpoint

Contoh endpoint untuk mengambil data:

```text
http://localhost:6543/api/v1/products
http://localhost:6543/api/v1/users
http://localhost:6543/api/v1/orders
```

## 4. Menjalankan Migrasi Database

```powershell
alembic upgrade head
```

## 5. Menjalankan Pengujian Otomatis

Untuk menjalankan seluruh pengujian:

```powershell
pytest -v
```

Untuk menjalankan pengujian User dan Order:

```powershell
pytest tests/test_user_order_api.py -v
```

Untuk melihat code coverage:

```powershell
pytest --cov=products_api --cov-report=term-missing
```

---

# HASIL AKHIR

Berdasarkan seluruh tahapan yang telah dilakukan, aplikasi Products API berhasil dikembangkan menggunakan Pyramid Framework dan PostgreSQL. Aplikasi memiliki fitur pengelolaan produk melalui operasi CRUD serta pengembangan tambahan berupa pengelolaan User dan Order.

Pengembangan User dan Order telah menerapkan relasi one-to-many menggunakan Foreign Key dan relationship pada SQLAlchemy. Validasi data dilakukan menggunakan Marshmallow, pengelolaan database dipisahkan melalui service layer, dan perubahan struktur database dikelola menggunakan Alembic.

Pengujian otomatis menggunakan Pytest menunjukkan hasil:

```text
======================= 8 passed, 2 warnings =======================
```

Selain itu, pengujian code coverage menunjukkan cakupan sebesar 65%.

Dengan demikian, pengembangan Products API beserta tugas praktikum User dan Order API telah berhasil diselesaikan. Seluruh delapan pengujian otomatis berhasil dijalankan tanpa kegagalan.
