import tkinter as tk
from tkinter import messagebox
import random
import string
import pyperclip

# Colors
BG = "#0F172A"
FRAME = "#1E293B"
BUTTON = "#0EA5E9"
TEXT = "#FFFFFF"
TITLE = "#FACC15"

# Generate Password
def generate_password():

    chars = ""

    if lower_var.get():
        chars += string.ascii_lowercase

    if upper_var.get():
        chars += string.ascii_uppercase

    if number_var.get():
        chars += string.digits

    if symbol_var.get():
        chars += string.punctuation

    if chars == "":
        messagebox.showerror("Error","Select at least one option")
        return

    length = int(length_spin.get())

    password = "".join(random.choice(chars) for i in range(length))

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

    strength(password)

# Password Strength
def strength(password):

    score = 0

    if len(password) >= 8:
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 2:
        strength_label.config(text="Weak 🔴", fg="red")

    elif score == 3 or score == 4:
        strength_label.config(text="Medium 🟡", fg="orange")

    else:
        strength_label.config(text="Strong 🟢", fg="lightgreen")

# Copy
def copy_password():

    pwd = password_entry.get()

    if pwd == "":
        return

    pyperclip.copy(pwd)
    messagebox.showinfo("Copied","Password copied!")

# Reset
def reset():

    password_entry.delete(0, tk.END)
    strength_label.config(text="")

# Window
root = tk.Tk()

root.title("Random Password Generator")

root.geometry("520x520")

root.configure(bg=BG)



title = tk.Label(
    root,
    text="🔐 Password Generator",
    font=("Arial",22,"bold"),
    bg=BG,
    fg=TITLE
)

title.pack(pady=15)

frame = tk.Frame(root,bg=FRAME)
frame.pack(padx=20,pady=10,fill="both")

# Length
tk.Label(
    frame,
    text="Password Length",
    bg=FRAME,
    fg=TEXT,
    font=("Arial",12)
).pack(pady=5)

length_spin = tk.Spinbox(
    frame,
    from_=6,
    to=50,
    width=8,
    font=("Arial",12)
)
length_spin.pack()

#--
lower_var = tk.BooleanVar(value=True)
upper_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)

tk.Checkbutton(
    frame,
    text="Lowercase",
    variable=lower_var,
    bg=FRAME,
    fg=TEXT,
    selectcolor=FRAME
).pack(anchor="w")

tk.Checkbutton(
    frame,
    text="Uppercase",
    variable=upper_var,
    bg=FRAME,
    fg=TEXT,
    selectcolor=FRAME
).pack(anchor="w")

tk.Checkbutton(
    frame,
    text="Numbers",
    variable=number_var,
    bg=FRAME,
    fg=TEXT,
    selectcolor=FRAME
).pack(anchor="w")

tk.Checkbutton(
    frame,
    text="Symbols",
    variable=symbol_var,
    bg=FRAME,
    fg=TEXT,
    selectcolor=FRAME
).pack(anchor="w")

# --
tk.Button(
    frame,
    text="Generate Password",
    bg=BUTTON,
    fg="white",
    font=("Arial",12,"bold"),
    command=generate_password
).pack(pady=15)

password_entry = tk.Entry(
    frame,
    width=35,
    font=("Consolas",14)
)

password_entry.pack(pady=5)

strength_label = tk.Label(
    frame,
    text="",
    bg=FRAME,
    fg="white",
    font=("Arial",12,"bold")
)

strength_label.pack()  

# --
btn_frame = tk.Frame(root,bg=BG)
btn_frame.pack(pady=15)

tk.Button(
    btn_frame,
    text="Copy",
    bg="green",
    fg="white",
    width=12,
    command=copy_password
).grid(row=0,column=0,padx=10)

tk.Button(
    btn_frame,
    text="Reset",
    bg="red",
    fg="white",
    width=12,
    command=reset
).grid(row=0,column=1,padx=10)

root.mainloop()