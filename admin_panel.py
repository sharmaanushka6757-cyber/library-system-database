import tkinter as tk
from db import connect_db
from tkinter import messagebox

def add_book(title,author,category,quantity):

    conn = connect_db()
    cursor = conn.cursor()

    query = "INSERT INTO books(title,author,category,quantity) VALUES(%s,%s,%s,%s)"

    cursor.execute(query,(title,author,category,quantity))
    conn.commit()

    messagebox.showinfo("Success","Book Added")

def open_admin():

    root = tk.Tk()
    root.title("Admin Panel")
    root.geometry("500x400")
    root.configure(bg="white")

    tk.Label(root,
    text="Admin Dashboard",
    font=("Arial",20),
    fg="blue",
    bg="white").pack(pady=20)

    title = tk.Entry(root)
    title.pack(pady=5)
    title.insert(0,"Book Title")

    author = tk.Entry(root)
    author.pack(pady=5)
    author.insert(0,"Author")

    category = tk.Entry(root)
    category.pack(pady=5)
    category.insert(0,"Category")

    quantity = tk.Entry(root)
    quantity.pack(pady=5)
    quantity.insert(0,"Quantity")

    btn = tk.Button(root,
    text="Add Book",
    bg="blue",
    fg="white",
    command=lambda:add_book(title.get(),author.get(),category.get(),quantity.get()))

    btn.pack(pady=20)

    root.mainloop()