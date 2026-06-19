import customtkinter as ctk
from tkinter import filedialog
from tkinter import messagebox
import os

from src.key_manager import (
    generate_key,
    load_key,
    key_exists
)

from src.encryption import encrypt_file
from src.decryption import decrypt_file
from src.logger import write_log

from src.utilities import (
    get_file_size,
    get_last_modified,
    get_file_type
)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title("SecureVault Pro")
app.geometry("1000x700")

selected_file = ""


def browse_file():

    global selected_file

    selected_file = filedialog.askopenfilename()

    if selected_file:

        file_label.configure(
            text=os.path.basename(selected_file)
        )

        info_box.delete("1.0", "end")

        info_box.insert(
            "end",
            f"File: {os.path.basename(selected_file)}\n"
        )

        info_box.insert(
            "end",
            f"Type: {get_file_type(selected_file)}\n"
        )

        info_box.insert(
            "end",
            f"Size: {get_file_size(selected_file)}\n"
        )

        info_box.insert(
            "end",
            f"Modified: {get_last_modified(selected_file)}"
        )


def generate_new_key():

    generate_key()

    write_log("Generated new key")

    messagebox.showinfo(
        "Success",
        "Encryption key generated successfully."
    )


def encrypt_selected():

    if not selected_file:

        messagebox.showerror(
            "Error",
            "Select a file first."
        )
        return

    if not key_exists():

        messagebox.showerror(
            "Error",
            "Generate a key first."
        )
        return

    key = load_key()

    encrypted_path = encrypt_file(
        selected_file,
        key
    )

    log_box.insert(
        "end",
        f"Encrypted -> {encrypted_path}\n"
    )

    write_log(
        f"Encrypted {selected_file}"
    )

    progress.set(1)

    messagebox.showinfo(
        "Success",
        "File encrypted successfully."
    )


def decrypt_selected():

    if not selected_file:

        messagebox.showerror(
            "Error",
            "Select a file first."
        )
        return

    if not key_exists():

        messagebox.showerror(
            "Error",
            "Generate a key first."
        )
        return

    try:

        key = load_key()

        decrypted_path = decrypt_file(
            selected_file,
            key
        )

        log_box.insert(
            "end",
            f"Decrypted -> {decrypted_path}\n"
        )

        write_log(
            f"Decrypted {selected_file}"
        )

        progress.set(1)

        messagebox.showinfo(
            "Success",
            "File decrypted successfully."
        )

    except Exception:

        messagebox.showerror(
            "Error",
            "Invalid encrypted file."
        )


title = ctk.CTkLabel(
    app,
    text="SecureVault Pro",
    font=("Arial", 30, "bold")
)

title.pack(pady=20)

file_label = ctk.CTkLabel(
    app,
    text="No File Selected"
)

file_label.pack()

browse_button = ctk.CTkButton(
    app,
    text="Browse File",
    command=browse_file
)

browse_button.pack(pady=10)

generate_key_button = ctk.CTkButton(
    app,
    text="Generate Key",
    command=generate_new_key
)

generate_key_button.pack(pady=10)

encrypt_button = ctk.CTkButton(
    app,
    text="Encrypt File",
    command=encrypt_selected
)

encrypt_button.pack(pady=10)

decrypt_button = ctk.CTkButton(
    app,
    text="Decrypt File",
    command=decrypt_selected
)

decrypt_button.pack(pady=10)

progress = ctk.CTkProgressBar(
    app,
    width=400
)

progress.pack(pady=20)

progress.set(0)

info_box = ctk.CTkTextbox(
    app,
    width=700,
    height=120
)

info_box.pack(pady=10)

log_box = ctk.CTkTextbox(
    app,
    width=700,
    height=200
)

log_box.pack(pady=20)

app.mainloop()