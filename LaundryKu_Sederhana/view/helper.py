"""VIEW - fungsi bantu tampilan yang dipakai semua halaman."""
import tkinter as tk
from tkinter import messagebox, ttk

BIRU_TUA = "#1F3A5F"
BIRU = "#2A9DF4"
LATAR = "#F4F7FB"


def tengah(window, lebar, tinggi):
    """Menaruh jendela tepat di tengah layar."""
    x = (window.winfo_screenwidth() - lebar) // 2
    y = (window.winfo_screenheight() - tinggi) // 2
    window.geometry(f"{lebar}x{tinggi}+{x}+{y}")


def rupiah(angka):
    return "Rp " + f"{int(angka):,}".replace(",", ".")


def atur_gaya():
    gaya = ttk.Style()
    gaya.theme_use("clam")
    gaya.configure("Treeview", rowheight=26, font=("Segoe UI", 10))
    gaya.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background=BIRU_TUA, foreground="white")
    gaya.map("Treeview", background=[("selected", BIRU)])


def aman(fungsi):
    """Pembungkus event tombol: error ditangkap dan ditampilkan sebagai pesan, program tidak crash."""
    def bungkus(*args, **kwargs):
        try:
            return fungsi(*args, **kwargs)
        except ValueError as e:                     # kesalahan input pengguna
            messagebox.showwarning("Periksa Input", str(e))
        except Exception as e:                      # kesalahan lain (mis. database)
            messagebox.showerror("Terjadi Kesalahan", str(e))
    return bungkus


def tombol(parent, teks, perintah, warna=BIRU):
    return tk.Button(parent, text=teks, command=perintah, bg=warna, fg="white", relief="flat",
                     font=("Segoe UI", 10, "bold"), padx=12, pady=5, cursor="hand2", activebackground=BIRU_TUA,
                     activeforeground="white")


def input_baris(parent, label, baris, show=""):
    """Membuat satu baris form: label + kotak isian. Mengembalikan Entry-nya."""
    tk.Label(parent, text=label, bg=LATAR, anchor="w").grid(row=baris, column=0, sticky="w", pady=4)
    entry = tk.Entry(parent, width=26, show=show, relief="solid", bd=1)
    entry.grid(row=baris, column=1, pady=4, padx=(8, 0))
    return entry


def buat_tabel(parent, kolom, tinggi=12):
    """kolom = [(id, judul, lebar), ...]. Mengembalikan (frame, treeview)."""
    frame = tk.Frame(parent)
    tree = ttk.Treeview(frame, columns=[k[0] for k in kolom], show="headings", height=tinggi, selectmode="browse")
    for id_, judul, lebar in kolom:
        tree.heading(id_, text=judul)
        tree.column(id_, width=lebar)
    scroll = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scroll.set)
    tree.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")
    tree.tag_configure("merah", background="#FFD6D6")
    return frame, tree


def isi_tabel(tree, baris):
    """baris = [(id, (nilai kolom...), tag), ...]"""
    dipilih = tree.selection()                      # ingat baris yang sedang dipilih
    tree.delete(*tree.get_children())
    for id_, nilai, tag in baris:
        tree.insert("", "end", iid=str(id_), values=nilai, tags=(tag,) if tag else ())
    if dipilih and tree.exists(dipilih[0]):
        tree.selection_set(dipilih[0])              # pilih lagi setelah tabel dimuat ulang


def terpilih(tree):
    """ID baris yang dipilih di tabel (atau None)."""
    pilihan = tree.selection()
    return int(pilihan[0]) if pilihan else None


def isi_entry(entry, nilai):
    entry.delete(0, "end")
    entry.insert(0, "" if nilai is None else nilai)
