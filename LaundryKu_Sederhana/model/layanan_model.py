"""MODEL - query tabel layanan."""
from config.database import ambil, jalankan


class LayananModel:
    def semua(self):
        return ambil("SELECT * FROM layanan ORDER BY jenis_layanan, nama_layanan")

    def cari_id(self, id_layanan):
        hasil = ambil("SELECT * FROM layanan WHERE id_layanan = ?", (id_layanan,))
        return hasil[0] if hasil else None

    def tambah(self, nama, jenis, harga, hari):
        jalankan("INSERT INTO layanan (nama_layanan, jenis_layanan, harga_per_kg_atau_pcs, estimasi_hari) "
                 "VALUES (?, ?, ?, ?)", (nama, jenis, harga, hari))

    def ubah(self, id_layanan, nama, jenis, harga, hari):
        jalankan("UPDATE layanan SET nama_layanan=?, jenis_layanan=?, harga_per_kg_atau_pcs=?, estimasi_hari=? "
                 "WHERE id_layanan=?", (nama, jenis, harga, hari, id_layanan))

    def hapus(self, id_layanan):
        jalankan("DELETE FROM layanan WHERE id_layanan = ?", (id_layanan,))
