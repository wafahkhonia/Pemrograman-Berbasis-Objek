"""MODEL - query tabel pelanggan."""
from config.database import ambil, jalankan


class PelangganModel:
    def semua(self, cari=""):
        like = f"%{cari}%"
        return ambil("SELECT * FROM pelanggan WHERE nama LIKE ? OR no_hp LIKE ? ORDER BY nama", (like, like))

    def tambah(self, nama, no_hp, alamat):
        jalankan("INSERT INTO pelanggan (nama, no_hp, alamat) VALUES (?, ?, ?)", (nama, no_hp, alamat))

    def ubah(self, id_pelanggan, nama, no_hp, alamat):
        jalankan("UPDATE pelanggan SET nama=?, no_hp=?, alamat=? WHERE id_pelanggan=?",
                 (nama, no_hp, alamat, id_pelanggan))

    def hapus(self, id_pelanggan):
        jalankan("DELETE FROM pelanggan WHERE id_pelanggan = ?", (id_pelanggan,))
