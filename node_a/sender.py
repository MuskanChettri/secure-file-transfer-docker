import os
import requests
from cryptography.fernet import Fernet

KEY = os.environ["ENCRYPTION_KEY"].encode()

SERVER = "http://node_b:5000/upload"


def send_encrypted_file():

    with open("sample.txt", "rb") as f:
        data = f.read()

    # Encrypt the file
    fernet = Fernet(KEY)
    encrypted_data = fernet.encrypt(data)

    files = {
        "file": ("sample.txt", encrypted_data)
    }

    response = requests.post(
        SERVER,
        files=files,
        data={"encrypted": "false"}
    )

    print("Response:", response.status_code)
    print(response.text)


if __name__ == "__main__":
    send_encrypted_file()