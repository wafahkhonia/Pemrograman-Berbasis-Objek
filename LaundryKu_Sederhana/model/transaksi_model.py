"""MODEL - query transaksi, detail transaksi, dan data laporan."""
import sqlite3

from config.database import ambil, jalankan, koneksi

# Satu query JOIN untuk menampilkan transaksi lengkap dengan nama pelanggan dan layanan
SQL_DAFTAR = """
SELECT t.id_transaksi, t.nota_id, p.nama AS pelanggan, l.nama_layanan, d.berat_atau_jumlah,
       t.total_biaya, t.tanggal_masuk, t.tanggal_selesai, t.status_laundry, t.status_pembayaran, l.jenis_layanan
FROM transaksi t
JOIN pelanggan p        ON p.id_pelanggan = t.id_pelanggan
JOIN detail_transaksi d ON d.id_transaksi = t.id_transaksi
JOIN layanan l          ON l.id_layanan   = d.id_layanan
"""


class TransaksiModel:
    def simpan(self, nota_id, id_pelanggan, id_petugas, masuk, selesai, status_bayar, total, id_layanan, jumlah):
        """Menyimpan 2 tabel sekaligus. Kalau salah satu gagal, semuanya dibatalkan (rollback)."""
        conn = koneksi()
        try:
            cur = conn.execute(
                "INSERT INTO transaksi (nota_id, id_pelanggan, id_petugas, tanggal_masuk, tanggal_selesai, "
                "status_pembayaran, total_biaya) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (nota_id, id_pelanggan, id_petugas, masuk, selesai, status_bayar, total))
            conn.execute("INSERT INTO detail_transaksi (id_transaksi, id_layanan, berat_atau_jumlah, subtotal) "
                         "VALUES (?, ?, ?, ?)", (cur.lastrowid, id_layanan, jumlah, total))
            conn.commit()
        except sqlite3.Error as e:
            conn.rollback()
            raise Exception(f"Transaksi gagal disimpan: {e}")
        finally:
            conn.close()

    def semua(self, cari=""):
        like = f"%{cari}%"
        return ambil(SQL_DAFTAR + " WHERE t.nota_id LIKE ? OR p.nama LIKE ? ORDER BY t.id_transaksi DESC", (like, like))

    def cari_id(self, id_transaksi):
        hasil = ambil(SQL_DAFTAR + " WHERE t.id_transaksi = ?", (id_transaksi,))
        return hasil[0] if hasil else None

    def ubah_status(self, id_transaksi, status):
        jalankan("UPDATE transaksi SET status_laundry = ? WHERE id_transaksi = ?", (status, id_transaksi))

    def tandai_lunas(self, id_transaksi):
        jalankan("UPDATE transaksi SET status_pembayaran = 'Lunas' WHERE id_transaksi = ?", (id_transaksi,))

    def hapus(self, id_transaksi):
        jalankan("DELETE FROM transaksi WHERE id_transaksi = ?", (id_transaksi,))   # detail ikut terhapus

    # ---------- data untuk laporan & beranda ----------
    def ringkasan(self, dari=None):
        """Jumlah transaksi, omzet, dan piutang (belum lunas). dari = tanggal awal (YYYY-MM-DD) atau None."""
        where, par = ("WHERE date(tanggal_masuk) >= ?", (dari,)) if dari else ("", ())
        return ambil(
            "SELECT COUNT(*) AS jumlah, COALESCE(SUM(total_biaya), 0) AS omzet, "
            "COALESCE(SUM(CASE WHEN status_pembayaran='Belum Lunas' THEN total_biaya END), 0) AS piutang "
            f"FROM transaksi {where}", par)[0]

    def daftar_periode(self, dari=None):
        if dari:
            return ambil(SQL_DAFTAR + " WHERE date(t.tanggal_masuk) >= ? ORDER BY t.id_transaksi DESC", (dari,))
        return self.semua()

    def hitung_status(self, status):
        return ambil("SELECT COUNT(*) AS n FROM transaksi WHERE status_laundry = ?", (status,))[0]["n"]
