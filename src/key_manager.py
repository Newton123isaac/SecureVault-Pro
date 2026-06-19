from cryptography.fernet import Fernet
import os

KEY_FOLDER = "keys"
KEY_FILE = os.path.join(KEY_FOLDER, "secret.key")


def create_key_folder():
    os.makedirs(KEY_FOLDER, exist_ok=True)


def generate_key():
    create_key_folder()

    key = Fernet.generate_key()

    with open(KEY_FILE, "wb") as file:
        file.write(key)

    return key


def load_key():

    if not os.path.exists(KEY_FILE):
        return None

    with open(KEY_FILE, "rb") as file:
        return file.read()


def key_exists():
    return os.path.exists(KEY_FILE)