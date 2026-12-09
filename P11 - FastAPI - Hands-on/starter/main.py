from typing import Optional

from fastapi import FastAPI, HTTPException, Query, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="API KRS")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



# Data sementara menggunakan list Python
DATA: list[dict] = [
    {
        "kode": "IF25-22014",
        "nama": "Pengembangan Aplikasi Web",
        "sks": 3,
    },
    {
        "kode": "IF25-22017",
        "nama": "Pengembangan Aplikasi Mobile",
        "sks": 3,
    },
    {
        "kode": "IF25-21012",
        "nama": "Basis Data",
        "sks": 3,
    },
    {
        "kode": "IF25-21099",
        "nama": "Kerja Praktik",
        "sks": 2,
    },
]


# Model untuk validasi data masuk
class MatkulIn(BaseModel):
    kode: str = Field(
        pattern=r"^IF\d{2}-\d{5}$",
        description="Format kode: IF00-00000",
    )
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)


# Model untuk format data keluar
class MatkulOut(BaseModel):
    kode: str
    nama: str
    sks: int


# BERANDA
@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}


# BAGIAN 1: GET DAFTAR MATA KULIAH
@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(
    sks: Optional[int] = Query(default=None, ge=1, le=6),
    limit: int = Query(default=9, ge=1),
):
    hasil = DATA

    # Filter berdasarkan jumlah SKS jika parameter diberikan
    if sks is not None:
        hasil = [matkul for matkul in hasil if matkul["sks"] == sks]

    # Membatasi jumlah data yang ditampilkan
    return hasil[:limit]


# BAGIAN 2: GET DETAIL MATA KULIAH
@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail_matkul(kode: str):
    for matkul in DATA:
        if matkul["kode"] == kode:
            return matkul

    raise HTTPException(
        status_code=404,
        detail=f"Mata kuliah dengan kode {kode} tidak ditemukan",
    )


# SAPAAN
@app.get("/halo/{nama}")
def halo(nama: str):
    return {"pesan": f"Halo, {nama}! Selamat belajar FastAPI."}


# BAGIAN 3: POST TAMBAH MATA KULIAH
@app.post(
    "/matkul",
    response_model=MatkulOut,
    status_code=201,
)
def tambah_matkul(matkul_baru: MatkulIn):
    # Memeriksa apakah kode sudah digunakan
    for matkul in DATA:
        if matkul["kode"] == matkul_baru.kode:
            raise HTTPException(
                status_code=409,
                detail="Kode mata kuliah sudah terdaftar",
            )

    data_baru = matkul_baru.model_dump()
    DATA.append(data_baru)

    return data_baru


# BAGIAN 4: PUT UBAH MATA KULIAH
@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, data_baru: MatkulIn):
    for indeks, matkul in enumerate(DATA):
        if matkul["kode"] == kode:

            # Cegah penggunaan kode yang sudah dimiliki mata kuliah lain
            for data in DATA:
                if data["kode"] == data_baru.kode and data["kode"] != kode:
                    raise HTTPException(
                        status_code=409,
                        detail="Kode mata kuliah sudah digunakan",
                    )

            DATA[indeks] = data_baru.model_dump()
            return DATA[indeks]

    raise HTTPException(
        status_code=404,
        detail=f"Mata kuliah dengan kode {kode} tidak ditemukan",
    )


# BAGIAN 4: DELETE HAPUS MATA KULIAH
@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str):
    for indeks, matkul in enumerate(DATA):
        if matkul["kode"] == kode:
            DATA.pop(indeks)
            return Response(status_code=204)

    raise HTTPException(
        status_code=404,
        detail=f"Mata kuliah dengan kode {kode} tidak ditemukan",
    )