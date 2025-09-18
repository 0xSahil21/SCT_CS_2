import tkinter as tk
from tkinter import filedialog, messagebox
from cryptography.fernet import Fernet
import os

# ----------------- Encryption Functions -----------------
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)

def load_key():
    return open("secret.key", "rb").read()

def encrypt_image(filepath):
    try:
        key = load_key()
    except FileNotFoundError:
        generate_key()
        key = load_key()

    fernet = Fernet(key)

    with open(filepath, "rb") as file:
        original = file.read()

    encrypted = fernet.encrypt(original)

    enc_path = filepath + ".encrypted"
    with open(enc_path, "wb") as enc_file:
        enc_file.write(encrypted)

    messagebox.showinfo("Success", f"Image encrypted and saved as:\n{enc_path}")

def decrypt_image(filepath):
    key = load_key()
    fernet = Fernet(key)

    with open(filepath, "rb") as enc_file:
        encrypted = enc_file.read()

    decrypted = fernet.decrypt(encrypted)

    dec_path = filepath.replace(".encrypted", "_decrypted.jpg")
    with open(dec_path, "wb") as dec_file:
        dec_file.write(decrypted)

    messagebox.showinfo("Success", f"Image decrypted and saved as:\n{dec_path}")

# ----------------- UI -----------------
def select_file_encrypt():
    filepath = filedialog.askopenfilename(
        title="Select Image to Encrypt",
        filetypes=[("Image Files", "*.jpg *.png *.jpeg *.bmp *.gif")]
    )
    if filepath:
        encrypt_image(filepath)

def select_file_decrypt():
    filepath = filedialog.askopenfilename(
        title="Select Encrypted File",
        filetypes=[("Encrypted Files", "*.encrypted")]
    )
    if filepath:
        decrypt_image(filepath)

# ----------------- Styling Helpers -----------------
def on_enter(e):
    e.widget["background"] = "#444"
def on_leave(e):
    e.widget["background"] = e.widget.default_bg

# ----------------- MAIN WINDOW -----------------
root = tk.Tk()
root.title("Image Encryption Tool")
root.geometry("500x300")
root.resizable(False, False)

# Gradient Background
canvas = tk.Canvas(root, width=500, height=300)
canvas.pack(fill="both", expand=True)
canvas.create_rectangle(0, 0, 500, 300, fill="#1f1c2c", outline="")  # dark purple
canvas.create_rectangle(0, 150, 500, 300, fill="#928DAB", outline="")  # gradient

frame = tk.Frame(root, bg="#1f1c2c")
frame.place(relx=0.5, rely=0.5, anchor="center")

label = tk.Label(
    frame,
    text="Image Encryption Tool",
    font=("Helvetica", 18, "bold"),
    fg="white",
    bg="#1f1c2c"
)
label.pack(pady=20)

# Buttons
btn_encrypt = tk.Button(
    frame, text="Encrypt Image",
    command=select_file_encrypt,
    width=20, height=2,
    bg="#4CAF50", fg="white",
    font=("Arial", 12, "bold"),
    relief="flat", bd=0
)
btn_encrypt.default_bg = btn_encrypt["background"]
btn_encrypt.bind("<Enter>", on_enter)
btn_encrypt.bind("<Leave>", on_leave)
btn_encrypt.pack(pady=10)

btn_decrypt = tk.Button(
    frame, text="Decrypt Image",
    command=select_file_decrypt,
    width=20, height=2,
    bg="#2196F3", fg="white",
    font=("Arial", 12, "bold"),
    relief="flat", bd=0
)
btn_decrypt.default_bg = btn_decrypt["background"]
btn_decrypt.bind("<Enter>", on_enter)
btn_decrypt.bind("<Leave>", on_leave)
btn_decrypt.pack(pady=10)

root.mainloop()
