"""VIEW - halaman Transaksi: input cucian baru, pantau status, tandai lunas, lihat nota."""
import tkinter as tk
from tkinter import messagebox, ttk

from controller.transaksi_controller import TransaksiController
from view.helper import LATAR, aman, buat_tabel, isi_tabel, rupiah, terpilih, tombol


def ambil_id(teks):
    """Combobox berisi '3 - Siti', fungsi ini mengambil angka 3-nya."""
    return int(teks.split(" - ")[0]) if teks else None


class TransaksiView(tk.Frame):
    def __init__(self, parent, petugas):
        super().__init__(parent, bg=LATAR)
        self.controller = TransaksiController(petugas)

        # ---------- form transaksi baru ----------
        form = tk.LabelFrame(self, text=" Transaksi Baru ", bg=LATAR, padx=10, pady=8)
        form.pack(fill="x", padx=14, pady=(14, 6))
        tk.Label(form, text="Pelanggan", bg=LATAR).grid(row=0, column=0, sticky="w")
        self.c_pelanggan = ttk.Combobox(form, state="readonly", width=24)
        self.c_pelanggan.grid(row=1, column=0, padx=(0, 10))
        tk.Label(form, text="Layanan", bg=LATAR).grid(row=0, column=1, sticky="w")
        self.c_layanan = ttk.Combobox(form, state="readonly", width=24)
        self.c_layanan.grid(row=1, column=1, padx=(0, 10))
        self.c_layanan.bind("<<ComboboxSelected>>", lambda e: self.hitung())
        tk.Label(form, text="Berat (kg) / Jml (pcs)", bg=LATAR).grid(row=0, column=2, sticky="w")
        self.e_jumlah = tk.Entry(form, width=10, relief="solid", bd=1)
        self.e_jumlah.grid(row=1, column=2, padx=(0, 10))
        self.e_jumlah.bind("<KeyRelease>", lambda e: self.hitung())      # total berubah otomatis
        tk.Label(form, text="Total Biaya", bg=LATAR).grid(row=0, column=3, sticky="w")
        self.l_total = tk.Label(form, text="Rp 0", bg=LATAR, fg="#1F3A5F", font=("Segoe UI", 13, "bold"), width=11)
        self.l_total.grid(row=1, column=3)
        self.lunas = tk.BooleanVar()
        tk.Checkbutton(form, text="Langsung lunas (dibayar sekarang)", variable=self.lunas, bg=LATAR).grid(
            row=2, column=0, columnspan=2, sticky="w", pady=(8, 0))
        tombol(form, "Simpan Transaksi", self.simpan, "#27AE60").grid(row=2, column=2, columnspan=2, sticky="e", pady=(8, 0))

        # ---------- daftar transaksi ----------
        cari = tk.Frame(self, bg=LATAR)
        cari.pack(fill="x", padx=14, pady=(6, 4))
        tk.Label(cari, text="Cari nota / nama:", bg=LATAR).pack(side="left")
        self.e_cari = tk.Entry(cari, relief="solid", bd=1)
        self.e_cari.pack(side="left", padx=8)
        self.e_cari.bind("<KeyRelease>", lambda e: self.muat_tabel())
        tk.Label(cari, text="(baris merah = terlambat dikerjakan)", bg=LATAR, fg="#C0392B").pack(side="right")
        frame, self.tabel = buat_tabel(self, [
            ("nota", "No. Nota", 150), ("pelanggan", "Pelanggan", 100), ("layanan", "Layanan", 105),
            ("jumlah", "Jml", 45), ("total", "Total", 85), ("estimasi", "Estimasi", 80),
            ("status", "Status", 65), ("bayar", "Bayar", 80)], tinggi=9)
        frame.pack(fill="both", expand=True, padx=14)

        # ---------- tombol aksi ----------
        aksi = tk.Frame(self, bg=LATAR)
        aksi.pack(fill="x", padx=14, pady=10)
        tombol(aksi, "Proses", lambda: self.ubah_status("Proses"), "#E67E22").pack(side="left", padx=(0, 6))
        tombol(aksi, "Selesai", lambda: self.ubah_status("Selesai"), "#16A085").pack(side="left", padx=6)
        tombol(aksi, "Diambil", lambda: self.ubah_status("Diambil"), "#2980B9").pack(side="left", padx=6)
        tombol(aksi, "Tandai Lunas", self.tandai_lunas, "#27AE60").pack(side="left", padx=6)
        tombol(aksi, "Lihat Nota", self.lihat_nota, "#8E44AD").pack(side="left", padx=6)
        tombol(aksi, "Hapus", self.hapus, "#C0392B").pack(side="right")
        self.muat()

    # ---------- memuat data ----------
    @aman
    def muat(self):
        self.pelanggan = {f"{r['id_pelanggan']} - {r['nama']}": r["id_pelanggan"] for r in self.controller.daftar_pelanggan()}
        self.layanan = {f"{r['id_layanan']} - {r['nama_layanan']} ({rupiah(r['harga_per_kg_atau_pcs'])})": r["id_layanan"]
                        for r in self.controller.daftar_layanan()}
        self.c_pelanggan["values"] = list(self.pelanggan)
        self.c_layanan["values"] = list(self.layanan)
        self.muat_tabel()

    @aman
    def muat_tabel(self):
        baris = []
        for t in self.controller.daftar(self.e_cari.get()):
            tag = "merah" if self.controller.terlambat(t) else None
            baris.append((t["id_transaksi"], (t["nota_id"], t["pelanggan"], t["nama_layanan"],
                          f"{t['berat_atau_jumlah']:g}", rupiah(t["total_biaya"]), t["tanggal_selesai"],
                          t["status_laundry"], t["status_pembayaran"]), tag))
        isi_tabel(self.tabel, baris)

    def hitung(self):
        """Menampilkan total biaya langsung saat layanan / berat diisi (tanpa pesan error saat belum lengkap)."""
        try:
            total = self.controller.hitung_total(self.layanan[self.c_layanan.get()], self.e_jumlah.get())
            self.l_total.config(text=rupiah(total))
        except (ValueError, KeyError):
            self.l_total.config(text="Rp 0")

    # ---------- aksi tombol ----------
    @aman
    def simpan(self):
        nota = self.controller.simpan(self.pelanggan.get(self.c_pelanggan.get()), self.layanan.get(self.c_layanan.get()),
                                      self.e_jumlah.get(), self.lunas.get())
        messagebox.showinfo("Berhasil", f"Transaksi tersimpan.\nNo. Nota: {nota}")
        self.c_pelanggan.set(""); self.c_layanan.set(""); self.e_jumlah.delete(0, "end")
        self.lunas.set(False); self.l_total.config(text="Rp 0")
        self.muat_tabel()

    @aman
    def ubah_status(self, status):
        self.controller.ubah_status(terpilih(self.tabel), status)
        self.muat_tabel()

    @aman
    def tandai_lunas(self):
        self.controller.tandai_lunas(terpilih(self.tabel))
        self.muat_tabel()

    @aman
    def lihat_nota(self):
        messagebox.showinfo("Nota Laundry", self.controller.nota_teks(terpilih(self.tabel)))

    @aman
    def hapus(self):
        if terpilih(self.tabel) is not None and not messagebox.askyesno("Konfirmasi", "Hapus transaksi ini?"):
            return
        self.controller.hapus(terpilih(self.tabel))
        self.muat_tabel()
