"""VIEW - jendela login."""
import tkinter as tk
from tkinter import messagebox

from controller.auth_controller import AuthController
from view.helper import BIRU, BIRU_TUA, LATAR, aman, atur_gaya, input_baris, tengah, tombol


class LoginView(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Login - LaundryKu")
        self.configure(bg=LATAR)
        self.resizable(False, False)
        tengah(self, 380, 400)                      # muncul di tengah layar
        atur_gaya()
        self.controller = AuthController()
        self.petugas = None                         # diisi kalau login berhasil

        tk.Label(self, text="LaundryKu", bg=BIRU_TUA, fg="white", font=("Segoe UI", 22, "bold"), pady=14).pack(fill="x")
        tk.Label(self, text="Sistem Manajemen Laundry", bg=LATAR, fg=BIRU, font=("Segoe UI", 10)).pack(pady=(12, 2))
        tk.Label(self, text="Silakan masuk", bg=LATAR, font=("Segoe UI", 14, "bold")).pack(pady=(0, 14))

        form = tk.Frame(self, bg=LATAR)
        form.pack()
        self.e_user = input_baris(form, "Username", 0)
        self.e_pass = input_baris(form, "Password", 1, show="*")
        tombol(self, "MASUK", self.proses_login).pack(pady=22, ipadx=30)
        tk.Label(self, text="Akun awal: admin / password123", bg=LATAR, fg="gray").pack()

        self.bind("<Return>", lambda e: self.proses_login())    # tekan Enter = klik Masuk
        self.e_user.focus()

    @aman
    def proses_login(self):
        petugas = self.controller.login(self.e_user.get(), self.e_pass.get())
        messagebox.showinfo("Login Berhasil", f"Selamat datang, {petugas['nama']}!")
        self.petugas = petugas
        self.destroy()                              # tutup login, main.py lalu membuka dashboard
