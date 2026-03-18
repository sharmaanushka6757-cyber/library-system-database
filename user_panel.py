import tkinter as tk
from db import connect_db

def show_books(listbox):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT title,author,category,quantity FROM books")

    books = cursor.fetchall()

    listbox.delete(0,tk.END)

    for book in books:
        listbox.insert(tk.END,book)

def open_user():

    root = tk.Tk()
    root.title("User Panel")
    root.geometry("600x400")
    root.configure(bg="white")

    tk.Label(root,
    text="Available Books",
    font=("Arial",20),
    fg="blue",
    bg="white").pack(pady=20)

    listbox = tk.Listbox(root,width=80)
    listbox.pack()

    btn = tk.Button(root,
    text="Load Books",
    bg="blue",
    fg="white",
    command=lambda:show_books(listbox))

    btn.pack(pady=20)

    root.mainloop()