"""CONTROLLER - validasi data layanan dan harga."""
from model.layanan_model import LayananModel

JENIS = ["Kiloan", "Satuan", "Express"]


class LayananController:
    def __init__(self):
        self.model = LayananModel()

    def daftar(self):
        return self.model.semua()

    def _cek(self, nama, jenis, harga, hari):
        if not nama.strip():
            raise ValueError("Nama layanan wajib diisi.")
        if jenis not in JENIS:
            raise ValueError("Pilih jenis layanan.")
        if not harga.isdigit() or int(harga) <= 0:
            raise ValueError("Harga harus berupa angka lebih dari 0.")
        if not hari.isdigit() or int(hari) < 1:
            raise ValueError("Estimasi hari harus angka minimal 1.")
        return nama.strip(), jenis, int(harga), int(hari)

    def tambah(self, nama, jenis, harga, hari):
        self.model.tambah(*self._cek(nama, jenis, harga, hari))

    def ubah(self, id_layanan, nama, jenis, harga, hari):
        if id_layanan is None:
            raise ValueError("Pilih layanan dari tabel dulu.")
        self.model.ubah(id_layanan, *self._cek(nama, jenis, harga, hari))

    def hapus(self, id_layanan):
        if id_layanan is None:
            raise ValueError("Pilih layanan dari tabel dulu.")
        self.model.hapus(id_layanan)
