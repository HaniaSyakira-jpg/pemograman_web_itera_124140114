import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, Session

load_dotenv()

engine = create_engine(os.environ["DATABASE_URL"])

with engine.connect() as conn:
    print("Database:", conn.execute(
        text("SELECT current_database()")
    ).scalar())

    print("Tabel matkul tersedia:", conn.execute(
        text("""
            SELECT EXISTS (
                SELECT 1
                FROM information_schema.tables
                WHERE table_schema = 'public'
                AND table_name = 'matkul'
            )
        """)
    ).scalar())


class Base(DeclarativeBase):
    pass


def get_db():
    with Session(engine) as db:
        yield db