"""VIEW - halaman Laporan: omzet, piutang, dan daftar transaksi per periode."""
import tkinter as tk
from tkinter import ttk

from controller.transaksi_controller import LaporanController
from view.helper import BIRU, LATAR, aman, buat_tabel, isi_tabel, rupiah, tombol


class LaporanView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=LATAR)
        self.controller = LaporanController()

        atas = tk.Frame(self, bg=LATAR)
        atas.pack(fill="x", padx=14, pady=14)
        tk.Label(atas, text="Periode:", bg=LATAR).pack(side="left")
        self.c_periode = ttk.Combobox(atas, values=["Hari ini", "7 hari terakhir", "Semua"], state="readonly", width=18)
        self.c_periode.current(2)
        self.c_periode.pack(side="left", padx=8)
        tombol(atas, "Tampilkan", self.muat).pack(side="left")

        kartu = tk.Frame(self, bg=LATAR)
        kartu.pack(fill="x", padx=14)
        self.label = {}
        for i, (kunci, judul) in enumerate([("jumlah", "Jumlah Transaksi"), ("omzet", "Total Pendapatan"),
                                            ("piutang", "Belum Dibayar (Piutang)")]):
            k = tk.Frame(kartu, bg="white", padx=14, pady=10, relief="solid", bd=1)
            k.grid(row=0, column=i, padx=(0, 8), sticky="nsew")
            kartu.columnconfigure(i, weight=1)
            tk.Label(k, text=judul, bg="white", fg="gray").pack(anchor="w")
            self.label[kunci] = tk.Label(k, text="0", bg="white", fg=BIRU, font=("Segoe UI", 16, "bold"))
            self.label[kunci].pack(anchor="w")

        frame, self.tabel = buat_tabel(self, [
            ("nota", "No. Nota", 140), ("pelanggan", "Pelanggan", 110), ("layanan", "Layanan", 110),
            ("total", "Total", 90), ("status", "Status", 70), ("bayar", "Bayar", 85)], tinggi=12)
        frame.pack(fill="both", expand=True, padx=14, pady=14)
        self.muat()

    @aman
    def muat(self):
        ringkasan, daftar = self.controller.laporan(self.c_periode.get())
        self.label["jumlah"].config(text=str(ringkasan["jumlah"]))
        self.label["omzet"].config(text=rupiah(ringkasan["omzet"]))
        self.label["piutang"].config(text=rupiah(ringkasan["piutang"]))
        isi_tabel(self.tabel, [(t["id_transaksi"], (t["nota_id"], t["pelanggan"], t["nama_layanan"],
                                                    rupiah(t["total_biaya"]), t["status_laundry"], t["status_pembayaran"]),
                                "merah" if t["status_pembayaran"] == "Belum Lunas" else None) for t in daftar])
