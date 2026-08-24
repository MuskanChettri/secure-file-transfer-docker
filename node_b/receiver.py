from flask import Flask, request, jsonify
from cryptography.fernet import Fernet
import os

app = Flask(__name__)

KEY = os.environ["ENCRYPTION_KEY"].encode()

@app.route("/upload", methods=["POST"])
def upload():

    encrypted = request.form.get("encrypted", "false").lower()

    if encrypted != "true":
        print("ALERT: Unencrypted file transfer rejected!", flush=True)

        return jsonify({
            "status": "rejected",
            "message": "file is unencrypted"
        }), 400

    if "file" not in request.files:
        return jsonify({
            "status": "error",
            "message": "No file provided"
        }), 400

    uploaded_file = request.files["file"]
    encrypted_data = uploaded_file.read()

    try:
        fernet = Fernet(KEY)
        decrypted_data = fernet.decrypt(encrypted_data)

        output_path = "/app/received/" + uploaded_file.filename

        with open(output_path, "wb") as f:
            f.write(decrypted_data)

        print(
            f"Encrypted file accepted and saved: {output_path}",
            flush=True
        )

        return jsonify({
            "status": "accepted",
            "message": "Encrypted file accepted and written to disk",
            "file": uploaded_file.filename
        }), 200

    except Exception:
        print(
            "ALERT: File encryption verification/decryption failed!",
            flush=True
        )

        return jsonify({
            "status": "rejected",
            "message": "Invalid encrypted file"
        }), 400


app.run(host="0.0.0.0", port=5000)