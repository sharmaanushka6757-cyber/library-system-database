import tkinter as tk
from db import connect_db
from tkinter import messagebox

def register(name,username,password):

    conn = connect_db()
    cursor = conn.cursor()

    query = """
    INSERT INTO users(name,username,password,role)
    VALUES(%s,%s,%s,'user')
    """

    cursor.execute(query,(name,username,password))
    conn.commit()

    messagebox.showinfo("Success","Account Created")

def open_signup():

    root = tk.Tk()
    root.title("Student Sign Up")
    root.geometry("400x350")

    name = tk.Entry(root)
    name.pack(pady=5)
    name.insert(0,"Name")

    username = tk.Entry(root)
    username.pack(pady=5)
    username.insert(0,"Username")

    password = tk.Entry(root)
    password.pack(pady=5)
    password.insert(0,"Password")

    tk.Button(root,text="Register",
    bg="blue",fg="white",
    command=lambda:register(name.get(),username.get(),password.get())).pack(pady=20)

    root.mainloop()