import cv2
from pyzbar.pyzbar import decode
import requests
import time

API_URL = "http://127.0.0.1:8000/api/scan/"

cap = cv2.VideoCapture(0)

last_qr = None
last_time = 0

print("Scanner started...")

while True:

    ret, frame = cap.read()

    codes = decode(frame)

    for code in codes:

        qr_data = code.data.decode("utf-8")

        now = time.time()

        if qr_data != last_qr or now - last_time > 3:

            print("QR:", qr_data)

            data = {
                "serial": qr_data,
                "status": "VALID"
            }

            try:
                response = requests.post(API_URL, json=data)
                print("Sent:", response.status_code)
            except Exception as e:
                print("API error:", e)

            last_qr = qr_data
            last_time = now

    cv2.imshow("Scanner", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()