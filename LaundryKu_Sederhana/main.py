"""Titik masuk program. Jalankan: python main.py"""
from config.database import buat_tabel
from view.dashboard_view import DashboardView
from view.login_view import LoginView

if __name__ == "__main__":
    buat_tabel()                      # pastikan tabel database sudah ada
    login = LoginView()
    login.mainloop()                  # tampilkan login
    if login.petugas:                 # login berhasil -> buka dashboard
        DashboardView(login.petugas).mainloop()
