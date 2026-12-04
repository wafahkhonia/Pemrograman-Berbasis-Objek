"""MODEL - semua query untuk tabel petugas. Memakai tanda tanya (?) agar aman dari SQL injection."""
from config.database import ambil, jalankan


class PetugasModel:
    def cari_login(self, username, password_hash):
        hasil = ambil("SELECT * FROM petugas WHERE username = ? AND password = ?", (username, password_hash))
        return hasil[0] if hasil else None

    def semua(self):
        return ambil("SELECT * FROM petugas ORDER BY nama")

    def tambah(self, username, password_hash, nama):
        jalankan("INSERT INTO petugas (username, password, nama) VALUES (?, ?, ?)", (username, password_hash, nama))

    def ubah(self, id_petugas, username, nama, password_hash=None):
        if password_hash:
            jalankan("UPDATE petugas SET username=?, nama=?, password=? WHERE id_petugas=?",
                     (username, nama, password_hash, id_petugas))
        else:
            jalankan("UPDATE petugas SET username=?, nama=? WHERE id_petugas=?", (username, nama, id_petugas))

    def hapus(self, id_petugas):
        jalankan("DELETE FROM petugas WHERE id_petugas = ?", (id_petugas,))
