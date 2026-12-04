"""VIEW - halaman Petugas (akun login)."""
import tkinter as tk
from tkinter import messagebox

from controller.auth_controller import PetugasController
from view.helper import LATAR, aman, buat_tabel, input_baris, isi_entry, isi_tabel, terpilih, tombol


class PetugasView(tk.Frame):
    def __init__(self, parent, petugas_login):
        super().__init__(parent, bg=LATAR)
        self.controller = PetugasController(petugas_login)

        form = tk.LabelFrame(self, text=" Data Petugas ", bg=LATAR, padx=12, pady=10)
        form.pack(side="left", fill="y", padx=14, pady=14)
        self.e_nama = input_baris(form, "Nama", 0)
        self.e_user = input_baris(form, "Username", 1)
        self.e_pass = input_baris(form, "Password", 2, show="*")
        tk.Label(form, text="(saat Ubah, kosongkan jika\npassword tidak diganti)", bg=LATAR, fg="gray",
                 font=("Segoe UI", 8)).grid(row=3, column=0, columnspan=2)
        tombol(form, "Simpan", self.tambah).grid(row=4, column=0, columnspan=2, sticky="ew", pady=(14, 4))
        tombol(form, "Ubah", self.ubah, "#E67E22").grid(row=5, column=0, columnspan=2, sticky="ew", pady=4)
        tombol(form, "Hapus", self.hapus, "#C0392B").grid(row=6, column=0, columnspan=2, sticky="ew", pady=4)
        tombol(form, "Kosongkan", self.kosongkan, "gray").grid(row=7, column=0, columnspan=2, sticky="ew", pady=4)

        frame, self.tabel = buat_tabel(self, [("nama", "Nama", 170), ("user", "Username", 130)])
        frame.pack(side="right", fill="both", expand=True, padx=(0, 14), pady=14)
        self.tabel.bind("<<TreeviewSelect>>", self.pilih_baris)
        self.muat()

    @aman
    def muat(self):
        isi_tabel(self.tabel, [(r["id_petugas"], (r["nama"], r["username"]), None) for r in self.controller.daftar()])

    def pilih_baris(self, _event=None):
        if terpilih(self.tabel) is not None:
            nama, user = self.tabel.item(str(terpilih(self.tabel)), "values")
            isi_entry(self.e_nama, nama); isi_entry(self.e_user, user); isi_entry(self.e_pass, "")

    def kosongkan(self):
        for e in (self.e_nama, self.e_user, self.e_pass):
            e.delete(0, "end")
        self.tabel.selection_remove(self.tabel.selection())

    @aman
    def tambah(self):
        self.controller.tambah(self.e_user.get(), self.e_pass.get(), self.e_nama.get())
        messagebox.showinfo("Berhasil", "Petugas berhasil ditambahkan.")
        self.kosongkan(); self.muat()

    @aman
    def ubah(self):
        self.controller.ubah(terpilih(self.tabel), self.e_user.get(), self.e_pass.get(), self.e_nama.get())
        messagebox.showinfo("Berhasil", "Data petugas diperbarui.")
        self.kosongkan(); self.muat()

    @aman
    def hapus(self):
        if terpilih(self.tabel) is not None and not messagebox.askyesno("Konfirmasi", "Hapus petugas ini?"):
            return
        self.controller.hapus(terpilih(self.tabel))
        self.kosongkan(); self.muat()
