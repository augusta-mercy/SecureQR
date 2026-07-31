import qrcode
import os
import uuid

def generate_qr(data):

    folder = "static/qr"

    if not os.path.exists(folder):
        os.makedirs(folder)

    filename = f"{uuid.uuid4().hex}.png"

    filepath = os.path.join(folder, filename)

    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=5
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    img.save(filepath)

    return "qr/" + filename