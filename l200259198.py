import mysql.connector
from tkinter import *
from tkinter import ttk, messagebox

film_window = None


def koneksi():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="bioskop"
    )


def kelola_film():

    global film_window

    if film_window is not None and film_window.winfo_exists():
        film_window.lift()
        film_window.focus_force()
        return

    film_window = Toplevel()
    film_window.title("Kelola Film")
    film_window.geometry("900x500")

    window = film_window

    def tutup_window():
        global film_window
        film_window.destroy()
        film_window = None

    film_window.protocol(
        "WM_DELETE_WINDOW",
        tutup_window
    )

    Label(window, text="Judul").grid(row=0, column=0, padx=10, pady=5)
    entry_judul = Entry(window, width=30)
    entry_judul.grid(row=0, column=1)

    Label(window, text="Rating").grid(row=1, column=0, padx=10, pady=5)
    entry_rating = Entry(window, width=30)
    entry_rating.grid(row=1, column=1)

    Label(window, text="Genre").grid(row=2, column=0, padx=10, pady=5)
    entry_genre = Entry(window, width=30)
    entry_genre.grid(row=2, column=1)

    Label(window, text="Durasi").grid(row=3, column=0, padx=10, pady=5)
    entry_durasi = Entry(window, width=30)
    entry_durasi.grid(row=3, column=1)

    tree = ttk.Treeview(
        window,
        columns=("ID", "Judul", "Rating", "Genre", "Durasi"),
        show="headings"
    )

    tree.heading("ID", text="ID")
    tree.heading("Judul", text="Judul")
    tree.heading("Rating", text="Rating")
    tree.heading("Genre", text="Genre")
    tree.heading("Durasi", text="Durasi")

    tree.column("ID", width=50)
    tree.column("Judul", width=250)
    tree.column("Rating", width=100)
    tree.column("Genre", width=150)
    tree.column("Durasi", width=100)

    tree.grid(row=0, column=2, rowspan=10, padx=20, pady=10)

    def bersihkan_form():
        entry_judul.delete(0, END)
        entry_rating.delete(0, END)
        entry_genre.delete(0, END)
        entry_durasi.delete(0, END)

    def tampil_data():

        for item in tree.get_children():
            tree.delete(item)

        db = koneksi()
        cursor = db.cursor()

        cursor.execute("""
            SELECT id_film, judul, rating, genre, durasi
            FROM film
        """)

        data = cursor.fetchall()

        for row in data:
            tree.insert("", END, values=row)

        cursor.close()
        db.close()

    def tambah_film():

        judul = entry_judul.get().strip()
        rating = entry_rating.get().strip()
        genre = entry_genre.get().strip()
        durasi = entry_durasi.get().strip()

        if judul == "":
            messagebox.showerror(
                "Error",
                "Judul film wajib diisi"
            )
            return

        db = koneksi()
        cursor = db.cursor()

        sql = """
        INSERT INTO film
        (judul, rating, genre, durasi)
        VALUES (%s,%s,%s,%s)
        """

        cursor.execute(
            sql,
            (judul, rating, genre, durasi)
        )

        db.commit()

        cursor.close()
        db.close()

        messagebox.showinfo(
            "Sukses",
            "Film berhasil ditambahkan"
        )

        bersihkan_form()
        tampil_data()

    def pilih_data(event):

        data = tree.focus()

        if not data:
            return

        values = tree.item(data, "values")

        bersihkan_form()

        entry_judul.insert(0, values[1])
        entry_rating.insert(0, values[2])
        entry_genre.insert(0, values[3])
        entry_durasi.insert(0, values[4])

    tree.bind("<<TreeviewSelect>>", pilih_data)

    def update_film():

        data = tree.focus()

        if not data:
            messagebox.showerror(
                "Error",
                "Pilih data terlebih dahulu"
            )
            return

        values = tree.item(data, "values")
        id_film = values[0]

        db = koneksi()
        cursor = db.cursor()

        sql = """
        UPDATE film
        SET judul=%s,
            rating=%s,
            genre=%s,
            durasi=%s
        WHERE id_film=%s
        """

        cursor.execute(
            sql,
            (
                entry_judul.get(),
                entry_rating.get(),
                entry_genre.get(),
                entry_durasi.get(),
                id_film
            )
        )

        db.commit()

        cursor.close()
        db.close()

        messagebox.showinfo(
            "Sukses",
            "Film berhasil diupdate"
        )

        bersihkan_form()
        tampil_data()

    def hapus_film():

        data = tree.focus()

        if not data:
            messagebox.showerror(
                "Error",
                "Pilih data terlebih dahulu"
            )
            return

        values = tree.item(data, "values")
        id_film = values[0]

        konfirmasi = messagebox.askyesno(
            "Konfirmasi",
            "Yakin ingin menghapus film?"
        )

        if not konfirmasi:
            return

        db = koneksi()
        cursor = db.cursor()

        cursor.execute(
            "DELETE FROM film WHERE id_film=%s",
            (id_film,)
        )

        db.commit()

        cursor.close()
        db.close()

        messagebox.showinfo(
            "Sukses",
            "Film berhasil dihapus"
        )

        bersihkan_form()
        tampil_data()

    Button(
        window,
        text="Tambah",
        width=15,
        command=tambah_film
    ).grid(row=5, column=0, pady=5)

    Button(
        window,
        text="Update",
        width=15,
        command=update_film
    ).grid(row=5, column=1, pady=5)

    Button(
        window,
        text="Hapus",
        width=15,
        command=hapus_film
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