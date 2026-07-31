import cv2


def read_qr(image_path):

    img = cv2.imread(image_path)

    detector = cv2.QRCodeDetector()

    data, points, _ = detector.detectAndDecode(img)

    if data:
        return data

    return None