"""CONTROLLER - validasi data pelanggan sebelum dikirim ke model."""
from model.pelanggan_model import PelangganModel


class PelangganController:
    def __init__(self):
        self.model = PelangganModel()

    def daftar(self, cari=""):
        return self.model.semua(cari.strip())

    def _cek(self, nama, no_hp):
        if not nama.strip():
            raise ValueError("Nama pelanggan wajib diisi.")
        if not (no_hp.isdigit() and 8 <= len(no_hp) <= 15):
            raise ValueError("No. HP harus angka 8-15 digit (agar bisa dihubungi saat cucian selesai).")

    def tambah(self, nama, no_hp, alamat):
        self._cek(nama, no_hp.strip())
        self.model.tambah(nama.strip(), no_hp.strip(), alamat.strip())

    def ubah(self, id_pelanggan, nama, no_hp, alamat):
        if id_pelanggan is None:
            raise ValueError("Pilih pelanggan dari tabel dulu.")
        self._cek(nama, no_hp.strip())
        self.model.ubah(id_pelanggan, nama.strip(), no_hp.strip(), alamat.strip())

    def hapus(self, id_pelanggan):
        if id_pelanggan is None:
            raise ValueError("Pilih pelanggan dari tabel dulu.")
        self.model.hapus(id_pelanggan)
