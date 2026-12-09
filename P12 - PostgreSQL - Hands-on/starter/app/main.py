
from typing import Optional

from fastapi import FastAPI, HTTPException, Query, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from .database import engine
from .models import Matkul


app = FastAPI(title="API KRS PostgreSQL")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Model untuk validasi data masuk
class MatkulIn(BaseModel):
    kode: str = Field(
        pattern=r"^IF\d{2}-\d{5}$",
        description="Format kode: IF00-00000",
    )
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)
    deskripsi: Optional[str] = None


# Model untuk format data keluar
class MatkulOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    kode: str
    nama: str
    sks: int
    deskripsi: Optional[str] = None


# BERANDA
@app.get("/")
def beranda():
    return {"pesan": "API KRS PostgreSQL berjalan"}


# GET DAFTAR MATA KULIAH DARI POSTGRESQL
@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(
    sks: Optional[int] = Query(default=None, ge=1, le=6),
    limit: int = Query(default=9, ge=1),
):
    with Session(engine) as db:
        query = select(Matkul)

        if sks is not None:
            query = query.where(Matkul.sks == sks)

        query = query.order_by(Matkul.nama).limit(limit)

        hasil = db.scalars(query).all()
        return hasil


# GET DETAIL MATA KULIAH
@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail_matkul(kode: str):
    with Session(engine) as db:
        matkul = db.scalar(
            select(Matkul).where(Matkul.kode == kode)
        )

        if matkul is None:
            raise HTTPException(
                status_code=404,
                detail=f"Mata kuliah dengan kode {kode} tidak ditemukan",
            )

        return matkul


# SAPAAN
@app.get("/halo/{nama}")
def halo(nama: str):
    return {
        "pesan": f"Halo, {nama}! Selamat belajar FastAPI."
    }


# POST TAMBAH MATA KULIAH KE POSTGRESQL
@app.post(
    "/matkul",
    response_model=MatkulOut,
    status_code=201,
)
def tambah_matkul(matkul_baru: MatkulIn):
    with Session(engine) as db:
        data_lama = db.scalar(
            select(Matkul).where(Matkul.kode == matkul_baru.kode)
        )

        if data_lama is not None:
            raise HTTPException(
                status_code=409,
                detail="Kode mata kuliah sudah terdaftar",
            )

        data_baru = Matkul(**matkul_baru.model_dump())

        db.add(data_baru)
        db.commit()
        db.refresh(data_baru)

        return data_baru


# PUT UBAH MATA KULIAH DI POSTGRESQL
@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, data_baru: MatkulIn):
    with Session(engine) as db:
        matkul = db.scalar(
            select(Matkul).where(Matkul.kode == kode)
        )

        if matkul is None:
            raise HTTPException(
                status_code=404,
                detail=f"Mata kuliah dengan kode {kode} tidak ditemukan",
            )

        # Cek apakah kode baru sudah digunakan mata kuliah lain
        kode_lain = db.scalar(
            select(Matkul).where(
                Matkul.kode == data_baru.kode,
                Matkul.id != matkul.id,
            )
        )

        if kode_lain is not None:
            raise HTTPException(
                status_code=409,
                detail="Kode mata kuliah sudah digunakan",
            )

        matkul.kode = data_baru.kode
        matkul.nama = data_baru.nama
        matkul.sks = data_baru.sks
        matkul.deskripsi = data_baru.deskripsi

        db.commit()
        db.refresh(matkul)

        return matkul


# DELETE HAPUS MATA KULIAH DARI POSTGRESQL
@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str):
    with Session(engine) as db:
        matkul = db.scalar(
            select(Matkul).where(Matkul.kode == kode)
        )

        if matkul is None:
            raise HTTPException(
                status_code=404,
                detail=f"Mata kuliah dengan kode {kode} tidak ditemukan",
            )

        db.delete(matkul)
        db.commit()

        return Response(status_code=204)
