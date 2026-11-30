
import io
from cryptography.fernet import Fernet

KEY_FILE = "secret.key"
ENCRYPTED_FILE = "private_dataset.encrypted"


def decrypt_file():

    with open(KEY_FILE, "rb") as file:
        key = file.read()

    cipher = Fernet(key)

    with open(ENCRYPTED_FILE, "rb") as file:
        encrypted_data = file.read()

    decrypted_data = cipher.decrypt(encrypted_data)

    print("Private dataset decrypted successfully!")

    return io.BytesIO(decrypted_data)

