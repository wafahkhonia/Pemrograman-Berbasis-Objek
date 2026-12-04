"""VIEW - halaman Pelanggan (CRUD + pencarian)."""
import tkinter as tk
from tkinter import messagebox

from controller.pelanggan_controller import PelangganController
from view.helper import (LATAR, aman, buat_tabel, input_baris, isi_entry, isi_tabel, terpilih, tombol)


class PelangganView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=LATAR)
        self.controller = PelangganController()

        form = tk.LabelFrame(self, text=" Data Pelanggan ", bg=LATAR, padx=12, pady=10)
        form.pack(side="left", fill="y", padx=14, pady=14)
        self.e_nama = input_baris(form, "Nama", 0)
        self.e_hp = input_baris(form, "No. HP", 1)
        self.e_alamat = input_baris(form, "Alamat", 2)
        tombol(form, "Simpan", self.tambah).grid(row=3, column=0, columnspan=2, sticky="ew", pady=(14, 4))
        tombol(form, "Ubah", self.ubah, "#E67E22").grid(row=4, column=0, columnspan=2, sticky="ew", pady=4)
        tombol(form, "Hapus", self.hapus, "#C0392B").grid(row=5, column=0, columnspan=2, sticky="ew", pady=4)
        tombol(form, "Kosongkan", self.kosongkan, "gray").grid(row=6, column=0, columnspan=2, sticky="ew", pady=4)

        kanan = tk.Frame(self, bg=LATAR)
        kanan.pack(side="right", fill="both", expand=True, padx=(0, 14), pady=14)
        cari = tk.Frame(kanan, bg=LATAR)
        cari.pack(fill="x", pady=(0, 8))
        tk.Label(cari, text="Cari nama / HP:", bg=LATAR).pack(side="left")
        self.e_cari = tk.Entry(cari, relief="solid", bd=1)
        self.e_cari.pack(side="left", padx=8)
        self.e_cari.bind("<KeyRelease>", lambda e: self.muat())     # hasil langsung berubah saat mengetik
        frame, self.tabel = buat_tabel(kanan, [("nama", "Nama", 150), ("hp", "No. HP", 110), ("alamat", "Alamat", 220)])
        frame.pack(fill="both", expand=True)
        self.tabel.bind("<<TreeviewSelect>>", self.pilih_baris)
        self.muat()

    @aman
    def muat(self):
        data = self.controller.daftar(self.e_cari.get())
        isi_tabel(self.tabel, [(r["id_pelanggan"], (r["nama"], r["no_hp"], r["alamat"]), None) for r in data])

    def pilih_baris(self, _event=None):
        id_ = terpilih(self.tabel)
        if id_ is not None:
            nama, hp, alamat = self.tabel.item(str(id_), "values")
            isi_entry(self.e_nama, nama); isi_entry(self.e_hp, hp); isi_entry(self.e_alamat, alamat)

    def kosongkan(self):
        for e in (self.e_nama, self.e_hp, self.e_alamat):
            e.delete(0, "end")
        self.tabel.selection_remove(self.tabel.selection())

    @aman
    def tambah(self):
        self.controller.tambah(self.e_nama.get(), self.e_hp.get(), self.e_alamat.get())
        messagebox.showinfo("Berhasil", "Pelanggan berhasil disimpan.")
        self.kosongkan(); self.muat()

    @aman
    def ubah(self):
        self.controller.ubah(terpilih(self.tabel), self.e_nama.get(), self.e_hp.get(), self.e_alamat.get())
        messagebox.showinfo("Berhasil", "Data pelanggan diperbarui.")
        self.kosongkan(); self.muat()

    @aman
    def hapus(self):
        if terpilih(self.tabel) is not None and not messagebox.askyesno("Konfirmasi", "Hapus pelanggan ini?"):
            return
        self.controller.hapus(terpilih(self.tabel))
        self.kosongkan(); self.muat()
