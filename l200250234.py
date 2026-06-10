import mysql.connector
from tkinter import *
from tkinter import ttk, messagebox

pelanggan_window = None


def koneksi():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="bioskop"
    )


def kelola_pelanggan():

    global pelanggan_window

    if pelanggan_window is not None and pelanggan_window.winfo_exists():
        pelanggan_window.lift()
        pelanggan_window.focus_force()
        return

    pelanggan_window = Toplevel()
    pelanggan_window.title("Kelola Pelanggan")
    pelanggan_window.geometry("1000x550")

    window = pelanggan_window

    def tutup_window():
        global pelanggan_window
        pelanggan_window.destroy()
        pelanggan_window = None

    pelanggan_window.protocol(
        "WM_DELETE_WINDOW",
        tutup_window
    )

    # ==========================
    # FORM
    # ==========================

    Label(window, text="Nama").grid(
        row=0, column=0, padx=10, pady=5
    )

    entry_nama = Entry(window, width=30)
    entry_nama.grid(row=0, column=1)

    Label(window, text="Umur").grid(
        row=1, column=0, padx=10, pady=5
    )

    entry_umur = Entry(window, width=30)
    entry_umur.grid(row=1, column=1)

    Label(window, text="No Telepon").grid(
        row=2, column=0, padx=10, pady=5
    )

    entry_telp = Entry(window, width=30)
    entry_telp.grid(row=2, column=1)

    Label(window, text="Email").grid(
        row=3, column=0, padx=10, pady=5
    )

    entry_email = Entry(window, width=30)
    entry_email.grid(row=3, column=1)

    # ==========================
    # TABEL
    # ==========================

    tree = ttk.Treeview(
        window,
        columns=(
            "ID",
            "Nama",
            "Umur",
            "Telepon",
            "Email"
        ),
        show="headings"
    )

    tree.heading("ID", text="ID")
    tree.heading("Nama", text="Nama")
    tree.heading("Umur", text="Umur")
    tree.heading("Telepon", text="No Telepon")
    tree.heading("Email", text="Email")

    tree.column("ID", width=60)
    tree.column("Nama", width=200)
    tree.column("Umur", width=80)
    tree.column("Telepon", width=150)
    tree.column("Email", width=250)

    tree.grid(
        row=0,
        column=2,
        rowspan=10,
        padx=20,
        pady=10
    )

    # ==========================
    # BERSIHKAN FORM
    # ==========================

    def bersihkan_form():

        entry_nama.delete(0, END)
        entry_umur.delete(0, END)
        entry_telp.delete(0, END)
        entry_email.delete(0, END)

        for item in tree.selection():
            tree.selection_remove(item)

    # ==========================
    # TAMPIL DATA
    # ==========================

    def tampil_data():

        for item in tree.get_children():
            tree.delete(item)

        db = koneksi()
        cursor = db.cursor()

        cursor.execute("""
            SELECT
                id_pelanggan,
                nama,
                umur,
                no_telp,
                email
            FROM pelanggan
        """)

        data = cursor.fetchall()

        for row in data:
            tree.insert("", END, values=row)

        cursor.close()
        db.close()

    # ==========================
    # PILIH DATA
    # ==========================

    def pilih_data(event):

        data = tree.focus()

        if not data:
            return

        values = tree.item(data, "values")

        entry_nama.delete(0, END)
        entry_umur.delete(0, END)
        entry_telp.delete(0, END)
        entry_email.delete(0, END)

        entry_nama.insert(0, values[1])
        entry_umur.insert(0, values[2])
        entry_telp.insert(0, values[3])
        entry_email.insert(0, values[4])

    tree.bind(
        "<<TreeviewSelect>>",
        pilih_data
    )

    # ==========================
    # TAMBAH
    # ==========================

    def tambah_pelanggan():

        nama = entry_nama.get().strip()
        umur = entry_umur.get().strip()
        telp = entry_telp.get().strip()
        email = entry_email.get().strip()

        if nama == "":
            messagebox.showerror(
                "Error",
                "Nama wajib diisi"
            )
            return

        if not umur.isdigit():
            messagebox.showerror(
                "Error",
                "Umur harus berupa angka"
            )
            return

        db = koneksi()
        cursor = db.cursor()

        cursor.execute(
            """
            INSERT INTO pelanggan
            (nama, umur, no_telp, email)
            VALUES (%s,%s,%s,%s)
            """,
            (nama, umur, telp, email)
        )

        db.commit()

        cursor.close()
        db.close()

        messagebox.showinfo(
            "Sukses",
            "Pelanggan berhasil ditambahkan"
        )

        bersihkan_form()
        tampil_data()

    # ==========================
    # UPDATE
    # ==========================

    def update_pelanggan():

        data = tree.focus()

        if not data:
            messagebox.showerror(
                "Error",
                "Pilih data terlebih dahulu"
            )
            return

        umur = entry_umur.get().strip()

        if not umur.isdigit():
            messagebox.showerror(
                "Error",
                "Umur harus berupa angka"
            )
            return

        values = tree.item(data, "values")

        db = koneksi()
        cursor = db.cursor()

        cursor.execute(
            """
            UPDATE pelanggan
            SET nama=%s,
                umur=%s,
                no_telp=%s,
                email=%s
            WHERE id_pelanggan=%s
            """,
            (
                entry_nama.get(),
                umur,
                entry_telp.get(),
                entry_email.get(),
                values[0]
            )
        )

        db.commit()

        cursor.close()
        db.close()

        messagebox.showinfo(
            "Sukses",
            "Pelanggan berhasil diupdate"
        )

        bersihkan_form()
        tampil_data()

    # ==========================
    # HAPUS
    # ==========================

    def hapus_pelanggan():

        data = tree.focus()

        if not data:
            messagebox.showerror(
                "Error",
                "Pilih data terlebih dahulu"
            )
            return

        values = tree.item(data, "values")

        if not messagebox.askyesno(
            "Konfirmasi",
            "Yakin ingin menghapus pelanggan?"
        ):
            return

        db = koneksi()
        cursor = db.cursor()

        cursor.execute(
            """
            DELETE FROM pelanggan
            WHERE id_pelanggan=%s
            """,
            (values[0],)
        )

        db.commit()

        cursor.close()
        db.close()

        messagebox.showinfo(
            "Sukses",
            "Pelanggan berhasil dihapus"
        )

        bersihkan_form()
        tampil_data()

    # ==========================
    # BUTTON
    # ==========================

    Button(
        window,
        text="Tambah",
        width=15,
        command=tambah_pelanggan
    ).grid(row=5, column=0, pady=5)

    Button(
        window,
        text="Update",
        width=15,
        command=update_pelanggan
    ).grid(row=5, column=1, pady=5)

    Button(
        window,
        text="Hapus",
        width=15,
        command=hapus_pelanggan
    ).grid(row=6, column=0, pady=5)

    Button(
        window,
        text="Refresh",
        width=15,
        command=tampil_data
    ).grid(row=6, column=1, pady=5)

    Button(
        window,
        text="Kembali",
        width=15,
        bg="red",
        fg="white",
        command=tutup_window
    ).grid(row=7, column=0, columnspan=2, pady=10)

    tampil_data()