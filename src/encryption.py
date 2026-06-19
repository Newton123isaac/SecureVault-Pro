from cryptography.fernet import Fernet
from pathlib import Path
import os

ENCRYPTED_FOLDER = "encrypted_files"


def create_encrypted_folder():
    os.makedirs(ENCRYPTED_FOLDER, exist_ok=True)


def encrypt_file(filepath, key):

    create_encrypted_folder()

    fernet = Fernet(key)

    with open(filepath, "rb") as file:
        data = file.read()

    encrypted_data = fernet.encrypt(data)

    filename = Path(filepath).name

    encrypted_path = os.path.join(
        ENCRYPTED_FOLDER,
        f"encrypted_{filename}"
    )

    with open(encrypted_path, "wb") as file:
        file.write(encrypted_data)

    return encrypted_path