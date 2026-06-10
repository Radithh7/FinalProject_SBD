import mysql.connector
from tkinter import *
from tkinter import ttk, messagebox

ticket_window = None

def koneksi():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="bioskop"
    )

def kelola_tiket():

    global ticket_window

    if ticket_window is not None and ticket_window.winfo_exists():
        ticket_window.lift()
        ticket_window.focus_force()
        return

    ticket_window = Toplevel()
    ticket_window.title("Kelola Tiket")
    ticket_window.geometry("1000x550")

    # ==========================
    # FORM
    # ==========================

    Label(ticket_window, text="Tanggal Pesan").grid(
        row=0, column=0, padx=10, pady=5
    )

    entry_tgl = Entry(ticket_window, width=30)
    entry_tgl.grid(row=0, column=1)

    Label(ticket_window, text="Harga").grid(
        row=1, column=0, padx=10, pady=5
    )

    entry_harga = Entry(ticket_window, width=30)
    entry_harga.grid(row=1, column=1)

    Label(ticket_window, text="Pelanggan").grid(
        row=2, column=0, padx=10, pady=5
    )

    combo_pelanggan = ttk.Combobox(
        ticket_window,
        width=27,
        state="readonly"
    )
    combo_pelanggan.grid(row=2, column=1)

    Label(ticket_window, text="Jadwal").grid(
        row=3, column=0, padx=10, pady=5
    )

    combo_jadwal = ttk.Combobox(
        ticket_window,
        width=27,
        state="readonly"
    )
    combo_jadwal.grid(row=3, column=1)

    Label(ticket_window, text="Kursi").grid(
        row=4, column=0, padx=10, pady=5
    )

    combo_kursi = ttk.Combobox(
        ticket_window,
        width=27,
        state="readonly"
    )
    combo_kursi.grid(row=4, column=1)

    Label(ticket_window, text="Status").grid(
        row=5, column=0, padx=10, pady=5
    )

    combo_status = ttk.Combobox(
        ticket_window,
        values=["Aktif", "Digunakan", "Batal"],
        width=27,
        state="readonly"
    )
    combo_status.grid(row=5, column=1)

    # ==========================
    # LOAD DATA COMBOBOX
    # ==========================

    def load_pelanggan():

        db = koneksi()
        cursor = db.cursor()

        cursor.execute("""
            SELECT id_pelanggan, nama
            FROM pelanggan
        """)

        combo_pelanggan["values"] = [
            f"{row[0]} - {row[1]}"
            for row in cursor.fetchall()
        ]

        cursor.close()
        db.close()

    def load_jadwal():

        db = koneksi()
        cursor = db.cursor()

        cursor.execute("""
            SELECT id_jadwal
            FROM jadwal
        """)

        combo_jadwal["values"] = [
            row[0]
            for row in cursor.fetchall()
        ]

        cursor.close()
        db.close()

    def load_kursi():

        db = koneksi()
        cursor = db.cursor()

        cursor.execute("""
            SELECT id_kursi
            FROM kursi
        """)

        combo_kursi["values"] = [
            row[0]
            for row in cursor.fetchall()
        ]

        cursor.close()
        db.close()

    # ==========================
    # TAMBAH TIKET
    # ==========================

    def tambah_tiket():

        pelanggan = combo_pelanggan.get()
        jadwal = combo_jadwal.get()
        kursi = combo_kursi.get()

        if pelanggan == "":
            messagebox.showerror(
                "Error",
                "Pilih pelanggan"
            )
            return

        id_pelanggan = pelanggan.split(" - ")[0]

        db = koneksi()
        cursor = db.cursor()

        cursor.execute(
            """
            INSERT INTO tiket
            (
                tgl_pesan,
                harga,
                id_kursi,
                id_jadwal,
                id_pelanggan,
                status
            )
            VALUES
            (
                %s,%s,%s,%s,%s,%s
            )
            """,
            (
                entry_tgl.get(),
                entry_harga.get(),
                kursi,
                jadwal,
                id_pelanggan,
                combo_status.get()
            )
        )

        db.commit()

        cursor.close()
        db.close()

        messagebox.showinfo(
            "Sukses",
            "Tiket berhasil ditambahkan"
        )

    # ==========================
    # BUTTON
    # ==========================

    Button(
        ticket_window,
        text="Tambah Tiket",
        width=15,
        command=tambah_tiket
    ).grid(row=6, column=0, columnspan=2, pady=10)

    # ==========================
    # LOAD AWAL
    # ==========================

    load_pelanggan()
    load_jadwal()
    load_kursi()