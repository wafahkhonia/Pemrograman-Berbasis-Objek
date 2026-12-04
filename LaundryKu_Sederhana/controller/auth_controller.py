"""CONTROLLER - login dan pengelolaan akun petugas (validasi input + aturan bisnis)."""
import hashlib

from model.petugas_model import PetugasModel


def hash_password(password):
    """Password tidak boleh disimpan apa adanya, jadi diubah menjadi hash SHA-256."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


class AuthController:
    def __init__(self):
        self.model = PetugasModel()

    def login(self, username, password):
        if not username.strip() or not password:
            raise ValueError("Username dan password wajib diisi.")
        petugas = self.model.cari_login(username.strip(), hash_password(password))
        if petugas is None:
            raise ValueError("Username atau password salah.")
        return petugas


class PetugasController:
    def __init__(self, petugas_login):
        self.model = PetugasModel()
        self.login = petugas_login

    def daftar(self):
        return self.model.semua()

    def _cek(self, username, nama):
        if not username.strip() or not nama.strip():
            raise ValueError("Nama dan username wajib diisi.")
        if " " in username.strip():
            raise ValueError("Username tidak boleh mengandung spasi.")

    def tambah(self, username, password, nama):
        self._cek(username, nama)
        if len(password) < 6:
            raise ValueError("Password minimal 6 karakter.")
        self.model.tambah(username.strip(), hash_password(password), nama.strip())

    def ubah(self, id_petugas, username, password, nama):
        if id_petugas is None:
            raise ValueError("Pilih petugas dari tabel dulu.")
        self._cek(username, nama)
        if password and len(password) < 6:
            raise ValueError("Password minimal 6 karakter.")
        self.model.ubah(id_petugas, username.strip(), nama.strip(), hash_password(password) if password else None)

    def hapus(self, id_petugas):
        if id_petugas is None:
            raise ValueError("Pilih petugas dari tabel dulu.")
        if id_petugas == self.login["id_petugas"]:
            raise ValueError("Akun yang sedang dipakai tidak boleh dihapus.")
        self.model.hapus(id_petugas)
