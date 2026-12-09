
from sqlalchemy import select
from app.database import Session, engine
from app.models import Matkul

kode_baru = "IF25-21040"

# BAGIAN 1: Menambahkan mata kuliah tanpa commit
with Session(engine) as db:
    print("=== MENAMBAHKAN MATA KULIAH ===")

    matkul_baru = Matkul(
        kode=kode_baru,
        nama="Pemrograman Lanjut",
        sks=3
    )

    db.add(matkul_baru)

    # db.commit() sengaja tidak digunakan
    print("Data ditambahkan ke session.")
    
    # Memeriksa data selama session masih aktif
    cek_session = db.scalar(
        select(Matkul).where(Matkul.kode == kode_baru)
    )

    if cek_session:
        print("Data terlihat di dalam session.")

# BAGIAN 2: Memeriksa database setelah session ditutup
with Session(engine) as db:
    print("\n=== PEMERIKSAAN DATABASE ===")

    cek_database = db.scalar(
        select(Matkul).where(Matkul.kode == kode_baru)
    )

    if cek_database is None:
        print("Data tidak ditemukan.")
        print("Data tidak tersimpan karena db.commit() tidak dijalankan.")
    else:
        print("Data ditemukan di database.")
