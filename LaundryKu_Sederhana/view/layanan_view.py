"""VIEW - halaman Layanan & harga."""
import tkinter as tk
from tkinter import messagebox, ttk

from controller.layanan_controller import JENIS, LayananController
from view.helper import (LATAR, aman, buat_tabel, input_baris, isi_entry, isi_tabel, rupiah, terpilih, tombol)


class LayananView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=LATAR)
        self.controller = LayananController()

        form = tk.LabelFrame(self, text=" Data Layanan ", bg=LATAR, padx=12, pady=10)
        form.pack(side="left", fill="y", padx=14, pady=14)
        self.e_nama = input_baris(form, "Nama layanan", 0)
        tk.Label(form, text="Jenis", bg=LATAR).grid(row=1, column=0, sticky="w", pady=4)
        self.c_jenis = ttk.Combobox(form, values=JENIS, state="readonly", width=23)
        self.c_jenis.grid(row=1, column=1, padx=(8, 0))
        self.c_jenis.current(0)
        self.e_harga = input_baris(form, "Harga / kg atau pcs", 2)
        self.e_hari = input_baris(form, "Estimasi (hari)", 3)
        tombol(form, "Simpan", self.tambah).grid(row=4, column=0, columnspan=2, sticky="ew", pady=(14, 4))
        tombol(form, "Ubah", self.ubah, "#E67E22").grid(row=5, column=0, columnspan=2, sticky="ew", pady=4)
        tombol(form, "Hapus", self.hapus, "#C0392B").grid(row=6, column=0, columnspan=2, sticky="ew", pady=4)
        tombol(form, "Kosongkan", self.kosongkan, "gray").grid(row=7, column=0, columnspan=2, sticky="ew", pady=4)

        frame, self.tabel = buat_tabel(self, [("nama", "Layanan", 150), ("jenis", "Jenis", 70), ("harga", "Harga", 90),
                                              ("hari", "Estimasi", 70)])
        frame.pack(side="right", fill="both", expand=True, padx=(0, 14), pady=14)
        self.tabel.bind("<<TreeviewSelect>>", self.pilih_baris)
        self.data = {}
        self.muat()

    @aman
    def muat(self):
        self.data = {r["id_layanan"]: r for r in self.controller.daftar()}
        isi_tabel(self.tabel, [(i, (r["nama_layanan"], r["jenis_layanan"], rupiah(r["harga_per_kg_atau_pcs"]),
                                    f"{r['estimasi_hari']} hari"), None) for i, r in self.data.items()])

    def pilih_baris(self, _event=None):
        r = self.data.get(terpilih(self.tabel))
        if r:
            isi_entry(self.e_nama, r["nama_layanan"]); self.c_jenis.set(r["jenis_layanan"])
            isi_entry(self.e_harga, r["harga_per_kg_atau_pcs"]); isi_entry(self.e_hari, r["estimasi_hari"])

    def kosongkan(self):
        for e in (self.e_nama, self.e_harga, self.e_hari):
            e.delete(0, "end")
        self.c_jenis.current(0)
        self.tabel.selection_remove(self.tabel.selection())

    @aman
    def tambah(self):
        self.controller.tambah(self.e_nama.get(), self.c_jenis.get(), self.e_harga.get(), self.e_hari.get())
        messagebox.showinfo("Berhasil", "Layanan berhasil disimpan.")
        self.kosongkan(); self.muat()

    @aman
    def ubah(self):
        self.controller.ubah(terpilih(self.tabel), self.e_nama.get(), self.c_jenis.get(), self.e_harga.get(),
                             self.e_hari.get())
        messagebox.showinfo("Berhasil", "Layanan diperbarui.")
        self.kosongkan(); self.muat()

    @aman
    def hapus(self):
        if terpilih(self.tabel) is not None and not messagebox.askyesno("Konfirmasi", "Hapus layanan ini?"):
            return
        self.controller.hapus(terpilih(self.tabel))
        self.kosongkan(); self.muat()
