"""CONFIG - koneksi database SQLite dan pembuatan tabel."""
import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "laundry.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "data", "schema.sql")


def koneksi():
    """Membuka koneksi ke database. Foreign key harus diaktifkan di SQLite."""
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row          # hasil query bisa dibaca per nama kolom
        conn.execute("PRAGMA foreign_keys = ON")
        return conn
    except sqlite3.Error as e:
        raise Exception(f"Database tidak bisa dibuka: {e}")


def ambil(sql, params=()):
    """Menjalankan SELECT, mengembalikan daftar baris."""
    conn = koneksi()
    try:
        return conn.execute(sql, params).fetchall()
    except sqlite3.Error as e:
        raise Exception(f"Gagal membaca data: {e}")
    finally:
        conn.close()


def jalankan(sql, params=()):
    """Menjalankan INSERT / UPDATE / DELETE (dengan commit)."""
    conn = koneksi()
    try:
        cur = conn.execute(sql, params)
        conn.commit()
        return cur.lastrowid
    except sqlite3.IntegrityError as e:
        conn.rollback()
        if "FOREIGN KEY" in str(e):
            raise Exception("Data masih dipakai data lain (misalnya sudah punya transaksi), jadi tidak bisa dihapus.")
        raise Exception("Data sudah ada / tidak valid (contoh: username kembar).")
    except sqlite3.Error as e:
        conn.rollback()
        raise Exception(f"Gagal menyimpan data: {e}")
    finally:
        conn.close()


def buat_tabel():
    """Membuat tabel dari schema.sql bila database masih kosong."""
    conn = koneksi()
    try:
        ada = conn.execute("SELECT name FROM sqlite_master WHERE name='petugas'").fetchone()
        if not ada:
            with open(SCHEMA_PATH, encoding="utf-8") as f:
                conn.executescript(f.read())
    finally:
        conn.close()
