import tkinter as tk
import login
import signup

def admin_login():
    login.open_login("admin")

def user_login():
    login.open_login("user")

def signup_user():
    signup.open_signup()

root = tk.Tk()
root.title("College Library System")
root.geometry("400x350")
root.configure(bg="white")

tk.Label(root,
text="College Library System",
font=("Arial",20),
fg="blue",
bg="white").pack(pady=30)

tk.Button(root,text="Admin Login",
bg="blue",fg="white",
width=20,
command=admin_login).pack(pady=5)

tk.Button(root,text="User Login",
bg="blue",fg="white",
width=20,
command=user_login).pack(pady=5)

tk.Button(root,text="Student Sign Up",
bg="blue",fg="white",
width=20,
command=signup_user).pack(pady=5)

root.mainloop()