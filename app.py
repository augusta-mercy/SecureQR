from flask import Flask, render_template, request, redirect

import os

from utils.qr_reader import read_qr
from utils.encryption import decrypt_message

from utils.encryption import encrypt_message
from utils.qr_generator import generate_qr
from utils.history_manager import (
    save_history,
    get_history,
    delete_history
)


app = Flask(__name__)




# ================= HOME =================

@app.route("/")
def home():
    return render_template("index.html")


# ================= ENCRYPT =================

@app.route("/encrypt", methods=["GET", "POST"])
def encrypt():

    encrypted_text = ""
    qr_image = ""

    if request.method == "POST":

        message = request.form["message"]
        password = request.form["password"]

        encrypted_text = encrypt_message(message, password)
        print("\nENCRYPTED TEXT:")
        print(encrypted_text)

        qr_image = generate_qr(encrypted_text)

        # Save History
        save_history(encrypted_text, qr_image)

    return render_template(
        "encrypt.html",
        encrypted_text=encrypted_text,
        qr_image=qr_image
    )


# ================= SCAN =================

# ================= SCAN =================

@app.route("/scan", methods=["GET", "POST"])
def scan():

    decrypted_message = ""

    if request.method == "POST":

        file = request.files["qr_image"]
        password = request.form["password"]

        if file:

            upload_folder = "static/uploads"
            os.makedirs(upload_folder, exist_ok=True)

            filepath = os.path.join(upload_folder, file.filename)
            file.save(filepath)

            encrypted_text = read_qr(filepath)

            print("\nREAD FROM QR:")
            print(encrypted_text)
            if encrypted_text:

                try:

                    print("Trying to decrypt...")

                    decrypted_message = decrypt_message(
                        encrypted_text,
                        password
                    )

                    print("Decrypted:", decrypted_message)

                except Exception as e:

                    print("Decrypt Error:", e)

                    decrypted_message = "Wrong Password or Invalid QR Code"

            else:

                print("QR could not be read.")

                decrypted_message = "Unable to Read QR Code"

    return render_template(
        "scan.html",
        decrypted_message=decrypted_message
    )

# ================= HISTORY =================

@app.route("/history")
def history():

    history_data = get_history()

    return render_template(
        "history.html",
        history=history_data
    )


# ================= DELETE HISTORY =================

@app.route("/delete/<int:index>")
def delete(index):

    delete_history(index)

    return redirect("/history")

# ================= ABOUT =================

@app.route("/about")
def about():

    return render_template("about.html")


# ================= RUN =================

if __name__ == "__main__":
    app.run(debug=True)
