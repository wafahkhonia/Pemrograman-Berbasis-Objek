"""VIEW - jendela utama: menu di kiri, isi halaman di kanan (ditumpuk, lalu dipilih dengan tkraise)."""
import tkinter as tk

from controller.transaksi_controller import LaporanController
from view.helper import BIRU, BIRU_TUA, LATAR, atur_gaya, rupiah, tengah
from view.laporan_view import LaporanView
from view.layanan_view import LayananView
from view.pelanggan_view import PelangganView
from view.petugas_view import PetugasView
from view.transaksi_view import TransaksiView


class BerandaView(tk.Frame):
    """Halaman awal: 4 angka ringkasan."""

    def __init__(self, parent, petugas):
        super().__init__(parent, bg=LATAR)
        self.petugas = petugas
        tk.Label(self, text=f"Halo, {petugas['nama']}!", bg=LATAR, font=("Segoe UI", 18, "bold")).pack(anchor="w", padx=20, pady=(20, 4))
        tk.Label(self, text="Ringkasan laundry hari ini", bg=LATAR, fg="gray").pack(anchor="w", padx=20)
        self.kartu = tk.Frame(self, bg=LATAR)
        self.kartu.pack(fill="x", padx=20, pady=20)
        self.muat()

    def muat(self):
        for w in self.kartu.winfo_children():
            w.destroy()
        d = LaporanController().beranda()
        data = [("Transaksi Hari Ini", d["hari_ini"]), ("Sedang Dikerjakan", d["proses"]),
                ("Siap Diambil", d["siap"]), ("Total Belum Lunas", rupiah(d["piutang"]))]
        for i, (judul, nilai) in enumerate(data):
            k = tk.Frame(self.kartu, bg="white", padx=16, pady=14, relief="solid", bd=1)
            k.grid(row=0, column=i, padx=6, sticky="nsew")
            tk.Label(k, text=judul, bg="white", fg="gray").pack(anchor="w")
            tk.Label(k, text=nilai, bg="white", fg=BIRU, font=("Segoe UI", 18, "bold")).pack(anchor="w")
            self.kartu.columnconfigure(i, weight=1)


class DashboardView(tk.Tk):
    def __init__(self, petugas):
        super().__init__()
        self.title(f"LaundryKu - {petugas['nama']}")
        tengah(self, 1000, 600)
        atur_gaya()

        menu = tk.Frame(self, bg=BIRU_TUA, width=170)
        menu.pack(side="left", fill="y")
        menu.pack_propagate(False)
        tk.Label(menu, text="LaundryKu", bg=BIRU_TUA, fg="white", font=("Segoe UI", 16, "bold"), pady=18).pack()

        isi = tk.Frame(self, bg=LATAR)
        isi.pack(side="right", fill="both", expand=True)

        # Card layout: semua halaman dibuat di tempat yang sama, yang tampil dipilih dengan tkraise()
        self.halaman = {
            "Beranda": BerandaView(isi, petugas), "Pelanggan": PelangganView(isi),
            "Layanan": LayananView(isi), "Transaksi": TransaksiView(isi, petugas),
            "Laporan": LaporanView(isi), "Petugas": PetugasView(isi, petugas)}
        for h in self.halaman.values():
            h.place(relx=0, rely=0, relwidth=1, relheight=1)

        for nama in self.halaman:
            tk.Button(menu, text=nama, command=lambda n=nama: self.buka(n), bg=BIRU_TUA, fg="white", relief="flat",
                      anchor="w", padx=20, pady=9, font=("Segoe UI", 11), activebackground=BIRU,
                      activeforeground="white", cursor="hand2").pack(fill="x")
        tk.Button(menu, text="Keluar", command=self.destroy, bg="#C0392B", fg="white", relief="flat",
                  pady=7).pack(side="bottom", fill="x", padx=14, pady=14)
        self.buka("Beranda")

    def buka(self, nama):
        halaman = self.halaman[nama]
        if hasattr(halaman, "muat"):
            halaman.muat()                         # muat ulang data tiap halaman dibuka
        halaman.tkraise()
