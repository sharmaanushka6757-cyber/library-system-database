import tkinter as tk
from tkinter import messagebox
from db import connect_db
import admin_panel
import user_panel

def check_login(username,password,role,root):

    conn = connect_db()
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE username=%s AND password=%s AND role=%s"

    cursor.execute(query,(username,password,role))

    result = cursor.fetchone()

    if result:

        root.destroy()

        if role == "admin":
            admin_panel.open_admin()

        else:
            user_panel.open_user()

    else:
        messagebox.showerror("Error","Invalid Login")

def open_login(role):

    root = tk.Tk()
    root.title("Login")
    root.geometry("400x300")
    root.configure(bg="white")

    tk.Label(root,
    text=f"{role.upper()} LOGIN",
    font=("Arial",20),
    fg="blue",
    bg="white").pack(pady=20)

    tk.Label(root,text="Username",bg="white").pack()
    username = tk.Entry(root)
    username.pack()

    tk.Label(root,text="Password",bg="white").pack()
    password = tk.Entry(root,show="*")
    password.pack()

    btn = tk.Button(root,
    text="Login",
    bg="blue",
    fg="white",
    command=lambda:check_login(username.get(),password.get(),role,root))

    btn.pack(pady=20)

    root.mainloop()