from tkinter import *
from tkinter import messagebox

from l200259198 import kelola_film
from l200250248 import kelola_studio
from l200250234 import kelola_pelanggan
from l200250262 import kelola_tiket

# ==================================
# FUNGSI MENU
# ==================================

def buka_film():
    kelola_film()

def buka_studio():
    kelola_studio()

def buka_pelanggan():
    kelola_pelanggan()

def buka_transaksi():
    kelola_tiket()

def buka_laporan():
    messagebox.showinfo(
        "Info",
        "Menu Laporan JOIN belum dibuat"
    )

def buka_statistik():
    messagebox.showinfo(
        "Info",
        "Menu Statistik belum dibuat"
    )

def keluar():
    if messagebox.askyesno(
        "Konfirmasi",
        "Yakin ingin keluar?"
    ):
        root.destroy()

# ==================================
# WINDOW UTAMA
# ==================================

root = Tk()
root.title("Sistem Informasi Bioskop")
root.geometry("700x650")
root.resizable(True, True)

# ==================================
# HEADER
# ==================================

Label(
    root,
    text="SISTEM INFORMASI BIOSKOP",
    font=("Arial", 20, "bold")
).pack(pady=15)

Label(
    root,
    text="Aplikasi Pengelolaan Data Bioskop",
    font=("Arial", 11)
).pack()

# ==================================
# MENU
# ==================================

frame_menu = Frame(root)
frame_menu.pack(expand=True)

Button(
    frame_menu,
    text="Kelola Film",
    width=30,
    height=2,
    command=buka_film
).pack(pady=5)

Button(
    frame_menu,
    text="Kelola Studio",
    width=30,
    height=2,
    command=buka_studio
).pack(pady=5)

Button(
    frame_menu,
    text="Kelola Pelanggan",
    width=30,
    height=2,
    command=buka_pelanggan
).pack(pady=5)

Button(
    frame_menu,
    text="Transaksi Tiket",
    width=30,
    height=2,
    command=buka_transaksi
).pack(pady=5)

Button(
    frame_menu,
    text="Laporan Data (JOIN)",
    width=30,
    height=2,
    command=buka_laporan
).pack(pady=5)

Button(
    frame_menu,
    text="Statistik Penjualan",
    width=30,
    height=2,
    command=buka_statistik
).pack(pady=5)

Button(
    frame_menu,
    text="Keluar",
    width=30,
    height=2,
    bg="red",
    fg="white",
    command=keluar
).pack(pady=15)

# ==================================
# FOOTER
# ==================================

Label(
    root,
    text="Project Basis Data - Sistem Bioskop",
    font=("Arial", 9)
).pack(side="bottom", pady=10)

root.mainloop()