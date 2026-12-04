"""CONTROLLER - aturan bisnis transaksi laundry: hitung biaya, estimasi selesai, status, nota, laporan."""
from datetime import date, datetime, timedelta

from model.layanan_model import LayananModel
from model.pelanggan_model import PelangganModel
from model.transaksi_model import TransaksiModel

URUTAN_STATUS = ["Baru", "Proses", "Selesai", "Diambil"]


class TransaksiController:
    def __init__(self, petugas_login):
        self.model = TransaksiModel()
        self.layanan_model = LayananModel()
        self.pelanggan_model = PelangganModel()
        self.login = petugas_login

    # ---------- data untuk combobox ----------
    def daftar_pelanggan(self):
        return self.pelanggan_model.semua()

    def daftar_layanan(self):
        return self.layanan_model.semua()

    # ---------- hitung & simpan ----------
    def _cek_jumlah(self, layanan, teks):
        try:
            jumlah = float(teks.replace(",", "."))
        except ValueError:
            raise ValueError("Berat / jumlah harus berupa angka.")
        if jumlah <= 0:
            raise ValueError("Berat / jumlah harus lebih dari 0.")
        if layanan["jenis_layanan"] == "Satuan" and jumlah != int(jumlah):
            raise ValueError("Layanan satuan harus bilangan bulat (pcs).")
        return jumlah

    def hitung_total(self, id_layanan, teks_jumlah):
        """Total biaya = harga layanan x berat/jumlah."""
        layanan = self.layanan_model.cari_id(id_layanan)
        jumlah = self._cek_jumlah(layanan, teks_jumlah)
        return round(layanan["harga_per_kg_atau_pcs"] * jumlah)

    def simpan(self, id_pelanggan, id_layanan, teks_jumlah, langsung_lunas):
        if id_pelanggan is None:
            raise ValueError("Pilih pelanggan dulu.")
        if id_layanan is None:
            raise ValueError("Pilih layanan dulu.")
        layanan = self.layanan_model.cari_id(id_layanan)
        jumlah = self._cek_jumlah(layanan, teks_jumlah)
        total = round(layanan["harga_per_kg_atau_pcs"] * jumlah)
        sekarang = datetime.now()
        nota = "LDR-" + sekarang.strftime("%Y%m%d%H%M%S")
        selesai = date.today() + timedelta(days=layanan["estimasi_hari"])      # estimasi selesai otomatis
        self.model.simpan(nota, id_pelanggan, self.login["id_petugas"], sekarang.strftime("%Y-%m-%d %H:%M"),
                          selesai.isoformat(), "Lunas" if langsung_lunas else "Belum Lunas", total,
                          id_layanan, jumlah)
        return nota

    # ---------- daftar & status ----------
    def daftar(self, cari=""):
        return self.model.semua(cari.strip())

    @staticmethod
    def terlambat(t):
        """Cucian dianggap terlambat jika belum selesai padahal sudah lewat tanggal estimasi."""
        return t["status_laundry"] in ("Baru", "Proses") and t["tanggal_selesai"] < date.today().isoformat()

    def ubah_status(self, id_transaksi, status_baru):
        if id_transaksi is None:
            raise ValueError("Pilih transaksi dari tabel dulu.")
        t = self.model.cari_id(id_transaksi)
        if status_baru == "Diambil" and t["status_pembayaran"] != "Lunas":
            raise ValueError("Cucian belum lunas! Terima pembayaran dulu (tombol 'Tandai Lunas').")
        if URUTAN_STATUS.index(status_baru) < URUTAN_STATUS.index(t["status_laundry"]):
            raise ValueError("Status tidak boleh mundur.")
        self.model.ubah_status(id_transaksi, status_baru)

    def tandai_lunas(self, id_transaksi):
        if id_transaksi is None:
            raise ValueError("Pilih transaksi dari tabel dulu.")
        self.model.tandai_lunas(id_transaksi)

    def hapus(self, id_transaksi):
        if id_transaksi is None:
            raise ValueError("Pilih transaksi dari tabel dulu.")
        self.model.hapus(id_transaksi)

    def nota_teks(self, id_transaksi):
        if id_transaksi is None:
            raise ValueError("Pilih transaksi dari tabel dulu.")
        t = self.model.cari_id(id_transaksi)
        satuan = "pcs" if t["jenis_layanan"] == "Satuan" else "kg"
        total = f"{t['total_biaya']:,}".replace(",", ".")
        return (f"=== LAUNDRYKU ===\nNota      : {t['nota_id']}\nPelanggan : {t['pelanggan']}\n"
                f"Masuk     : {t['tanggal_masuk']}\nEstimasi  : {t['tanggal_selesai']}\n"
                f"----------------------------\n{t['nama_layanan']}\n"
                f"  {t['berat_atau_jumlah']:g} {satuan}\nTOTAL     : Rp {total}\n"
                f"Bayar     : {t['status_pembayaran']}\nStatus    : {t['status_laundry']}\n"
                "----------------------------\nTerima kasih!")


class LaporanController:
    def __init__(self):
        self.model = TransaksiModel()

    def laporan(self, periode):
        """periode: 'Hari ini', '7 hari terakhir', atau 'Semua'."""
        dari = {"Hari ini": date.today(), "7 hari terakhir": date.today() - timedelta(days=6)}.get(periode)
        dari = dari.isoformat() if dari else None
        return self.model.ringkasan(dari), self.model.daftar_periode(dari)

    def beranda(self):
        return {"hari_ini": self.model.ringkasan(date.today().isoformat())["jumlah"],
                "proses": self.model.hitung_status("Proses") + self.model.hitung_status("Baru"),
                "siap": self.model.hitung_status("Selesai"),
                "piutang": self.model.ringkasan()["piutang"]}
