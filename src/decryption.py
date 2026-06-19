from cryptography.fernet import Fernet
from pathlib import Path
import os

DECRYPTED_FOLDER = "decrypted_files"


def create_decrypted_folder():
    os.makedirs(DECRYPTED_FOLDER, exist_ok=True)


def decrypt_file(filepath, key):

    create_decrypted_folder()

    fernet = Fernet(key)

    with open(filepath, "rb") as file:
        data = file.read()

    decrypted_data = fernet.decrypt(data)

    filename = Path(filepath).name

    decrypted_path = os.path.join(
        DECRYPTED_FOLDER,
        f"decrypted_{filename}"
    )

    with open(decrypted_path, "wb") as file:
        file.write(decrypted_data)

    return decrypted_path