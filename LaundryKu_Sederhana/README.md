# LaundryKu (Versi Sederhana) — Python · Tkinter · SQLite · MVC

## Cara menjalankan
1. Ekstrak zip, pastikan Python 3.8+ terpasang (Tkinter sudah bawaan Python).
2. Jalankan `python main.py`  (Windows: klik dua kali `jalankan.bat`).
3. Login: `admin` / `password123`  (akun lain pada data contoh: `kasir` / `kasir123`).

Tidak perlu install library apa pun. Database: `data/laundry.db` (bisa dibuka di DB Browser for SQLite;
skrip pembuatnya ada di `data/schema.sql`). Jika `laundry.db` dihapus, program membuat database kosong otomatis.

## Alur MVC (untuk dijelaskan saat presentasi)
```
Pengguna klik tombol  ->  VIEW (view/*.py)  ->  CONTROLLER (controller/*.py)  ->  MODEL (model/*.py)  ->  SQLite
                          hanya tampilan        validasi + aturan bisnis          query SQL (pakai ?)
```
| Folder | Tugas | Contoh |
|---|---|---|
| `config/` | koneksi database, buat tabel | `koneksi()`, `jalankan()`, `ambil()` |
| `model/` | satu file per tabel, berisi query SQL | `PelangganModel.tambah()` |
| `controller/` | cek input (kosong? angka?) lalu panggil model | `PelangganController._cek()` |
| `view/` | jendela & tombol Tkinter, tanpa SQL | `LoginView`, `DashboardView` |

Konsep dasar yang dipakai: OOP (kelas & objek), parameterized query (anti SQL injection), try-except
(`@aman` di `view/helper.py` menangkap error agar program tidak crash), foreign key & JOIN, hash password SHA-256,
`tkraise()` untuk berpindah halaman (card layout).

## Fitur sederhana tiap menu (dari masalah pemilik laundry)
| Menu | Fitur | Masalah yang dijawab |
|---|---|---|
| Pelanggan | tambah/ubah/hapus, cari nama atau HP | data pelanggan berantakan di buku |
| Layanan | harga per kg/pcs + estimasi hari | salah hitung harga, janji selesai tidak jelas |
| Transaksi | total otomatis, estimasi selesai otomatis, status Baru→Proses→Selesai→Diambil, tandai lunas, lihat nota, **baris merah = terlambat** | cucian terlambat/tertukar, tidak ada bukti nota |
| | cucian **tidak bisa "Diambil" sebelum lunas** | pelanggan ambil cucian tanpa bayar |
| Laporan | pendapatan & piutang per periode (hari ini / 7 hari / semua) | tidak tahu omzet dan siapa yang belum bayar |
| Petugas | tambah/ubah/hapus akun, password ter-hash | akun kasir dipakai bersama |

Catatan: satu transaksi berisi satu jenis layanan (tabel `detail_transaksi` tetap dipakai) agar kode mudah dijelaskan.
