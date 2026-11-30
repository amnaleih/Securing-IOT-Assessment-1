
import os
from cryptography.fernet import Fernet

PRIVATE_FILE = "Personal_Dataset.xlsx"
ENCRYPTED_FILE = "private_dataset.encrypted"
KEY_FILE = "secret.key"


def encrypt_file():

    if not os.path.exists(PRIVATE_FILE):
        raise FileNotFoundError(
            f"Private dataset not found: {PRIVATE_FILE}"
        )

    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as file:
            key = file.read()

        print("Existing encryption key loaded.")

    else:
        key = Fernet.generate_key()

        with open(KEY_FILE, "wb") as file:
            file.write(key)

        print("New encryption key generated.")

    cipher = Fernet(key)

    with open(PRIVATE_FILE, "rb") as file:
        original_data = file.read()

    encrypted_data = cipher.encrypt(original_data)

    with open(ENCRYPTED_FILE, "wb") as file:
        file.write(encrypted_data)

    print("Private dataset encrypted successfully!")
