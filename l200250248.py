import mysql.connector
from tkinter import *
from tkinter import ttk, messagebox

studio_window = None


def koneksi():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="bioskop"
    )


def kelola_studio():

    global studio_window

    if studio_window is not None and studio_window.winfo_exists():
        studio_window.lift()
        studio_window.focus_force()
        return

    studio_window = Toplevel()
    studio_window.title("Kelola Studio")
    studio_window.geometry("850x500")

    def tutup_window():
        global studio_window
        studio_window.destroy()
        studio_window = None

    studio_window.protocol(
        "WM_DELETE_WINDOW",
        tutup_window
    )

    window = studio_window

    # ==========================
    # FORM
    # ==========================

    Label(window, text="Nama Studio").grid(
        row=0, column=0, padx=10, pady=5
    )

    entry_nama = Entry(window, width=30)
    entry_nama.grid(row=0, column=1)

    Label(window, text="Tipe").grid(
        row=1, column=0, padx=10, pady=5
    )

    entry_tipe = Entry(window, width=30)
    entry_tipe.grid(row=1, column=1)

    Label(window, text="Kapasitas").grid(
        row=2, column=0, padx=10, pady=5
    )

    entry_kapasitas = Entry(window, width=30)
    entry_kapasitas.grid(row=2, column=1)

    # ==========================
    # TABEL
    # ==========================

    tree = ttk.Treeview(
        window,
        columns=("ID", "Nama", "Tipe", "Kapasitas"),
        show="headings"
    )

    tree.heading("ID", text="ID")
    tree.heading("Nama", text="Nama Studio")
    tree.heading("Tipe", text="Tipe")
    tree.heading("Kapasitas", text="Kapasitas")

    tree.column("ID", width=60)
    tree.column("Nama", width=200)
    tree.column("Tipe", width=150)
    tree.column("Kapasitas", width=100)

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
        entry_tipe.delete(0, END)
        entry_kapasitas.delete(0, END)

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
                id_studio,
                nama_studio,
                tipe,
                kapasitas
            FROM studio
        """)

        for row in cursor.fetchall():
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
        entry_tipe.delete(0, END)
        entry_kapasitas.delete(0, END)

        entry_nama.insert(0, values[1])
        entry_tipe.insert(0, values[2])
        entry_kapasitas.insert(0, values[3])

    tree.bind(
        "<<TreeviewSelect>>",
        pilih_data
    )

    # ==========================
    # TAMBAH
    # ==========================

    def tambah_studio():

        nama = entry_nama.get().strip()
        tipe = entry_tipe.get().strip()
        kapasitas = entry_kapasitas.get().strip()

        if nama == "":
            messagebox.showerror(
                "Error",
                "Nama studio wajib diisi"
            )
            return

        if not kapasitas.isdigit():
            messagebox.showerror(
                "Error",
                "Kapasitas harus berupa angka"
            )
            return

        db = koneksi()
        cursor = db.cursor()

        cursor.execute(
            """
            INSERT INTO studio
            (nama_studio, tipe, kapasitas)
            VALUES (%s,%s,%s)
            """,
            (nama, tipe, kapasitas)
        )

        db.commit()

        cursor.close()
        db.close()

        messagebox.showinfo(
            "Sukses",
            "Studio berhasil ditambahkan"
        )

        bersihkan_form()
        tampil_data()

    # ==========================
    # UPDATE
    # ==========================

    def update_studio():

        data = tree.focus()

        if not data:
            messagebox.showerror(
                "Error",
                "Pilih data terlebih dahulu"
            )
            return

        kapasitas = entry_kapasitas.get().strip()

        if not kapasitas.isdigit():
            messagebox.showerror(
                "Error",
                "Kapasitas harus berupa angka"
            )
            return

        values = tree.item(data, "values")

        db = koneksi()
        cursor = db.cursor()

        cursor.execute(
            """
            UPDATE studio
            SET nama_studio=%s,
                tipe=%s,
                kapasitas=%s
            WHERE id_studio=%s
            """,
            (
                entry_nama.get(),
                entry_tipe.get(),
                kapasitas,
                values[0]
            )
        )

        db.commit()

        cursor.close()
        db.close()

        messagebox.showinfo(
            "Sukses",
            "Studio berhasil diupdate"
        )

        bersihkan_form()
        tampil_data()

    # ==========================
    # HAPUS
    # ==========================

    def hapus_studio():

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
            "Yakin ingin menghapus studio?"
        ):
            return

        db = koneksi()
        cursor = db.cursor()

        cursor.execute(
            """
            DELETE FROM studio
            WHERE id_studio=%s
            """,
            (values[0],)
        )

        db.commit()

        cursor.close()
        db.close()

        messagebox.showinfo(
            "Sukses",
            "Studio berhasil dihapus"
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
        command=tambah_studio
    ).grid(row=4, column=0, pady=5)

    Button(
        window,
        text="Update",
        width=15,
        command=update_studio
    ).grid(row=4, column=1, pady=5)

    Button(
        window,
        text="Hapus",
        width=15,
        command=hapus_studio
    ).grid(row=5, column=0, pady=5)

    Button(
        window,
        text="Refresh",
        width=15,
        command=tampil_data
    ).grid(row=5, column=1, pady=5)

    Button(
        window,
        text="Kembali",
        width=15,
        bg="red",
        fg="white",
        command=tutup_window
    ).grid(row=6, column=0, columnspan=2, pady=10)

    tampil_data()