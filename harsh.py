import tkinter as tk
from tkinter import messagebox
import secrets
import string

# ---------- FUNCTIONS ----------

def generate_password():
    length = length_var.get()

    if length < 4:
        messagebox.showerror("Error", "Password length must be at least 4")
        return

    chars = ""
    if letters_var.get():
        chars += string.ascii_letters
    if numbers_var.get():
        chars += string.digits
    if symbols_var.get():
        chars += "!@#$%^&*()"

    if not chars:
        messagebox.showerror("Error", "Select at least one option")
        return

    password = ''.join(secrets.choice(chars) for _ in range(length))
    password_var.set(password)

    check_strength(password)


def copy_password():
    pwd = password_var.get()
    if pwd:
        root.clipboard_clear()
        root.clipboard_append(pwd)
        messagebox.showinfo("Copied", "Password copied to clipboard!")


def check_strength(password):
    strength = 0

    if any(c.islower() for c in password): strength += 1
    if any(c.isupper() for c in password): strength += 1
    if any(c.isdigit() for c in password): strength += 1
    if any(c in "!@#$%^&*()" for c in password): strength += 1

    if len(password) >= 12:
        strength += 1

    if strength <= 2:
        strength_label.config(text="Weak", fg="red")
    elif strength == 3 or strength == 4:
        strength_label.config(text="Medium", fg="orange")
    else:
        strength_label.config(text="Strong", fg="green")


# ---------- GUI SETUP ----------

root = tk.Tk()
root.title("Password Generator")
root.geometry("400x350")
root.resizable(False, False)

# Variables
length_var = tk.IntVar(value=12)
letters_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)
password_var = tk.StringVar()

# ---------- UI ----------

tk.Label(root, text="Password Generator", font=("Arial", 16, "bold")).pack(pady=10)

# Length
tk.Label(root, text="Password Length:").pack()
tk.Spinbox(root, from_=4, to=50, textvariable=length_var, width=5).pack(pady=5)

# Options
tk.Checkbutton(root, text="Include Letters", variable=letters_var).pack()
tk.Checkbutton(root, text="Include Numbers", variable=numbers_var).pack()
tk.Checkbutton(root, text="Include Symbols", variable=symbols_var).pack()

# Generate Button
tk.Button(root, text="Generate Password", command=generate_password, bg="#4CAF50", fg="white").pack(pady=10)

# Password Display
tk.Entry(root, textvariable=password_var, width=30, font=("Arial", 12), justify="center").pack(pady=5)

# Copy Button
tk.Button(root, text="Copy to Clipboard", command=copy_password).pack(pady=5)

# Strength Label
strength_label = tk.Label(root, text="Strength: ", font=("Arial", 10, "bold"))
strength_label.pack(pady=10)

# Run app
root.mainloop()