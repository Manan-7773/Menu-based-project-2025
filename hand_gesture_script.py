import cv2
from cvzone.HandTrackingModule import HandDetector
import subprocess
import os

detector = HandDetector(maxHands=1, detectionCon=0.75)
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("❌ Error: Could not open camera")
    exit()

opened_count = 0

while True:
    success, img = cap.read()
    if not success:
        print("❌ Error: Unable to read from camera")
        break

    hands, img = detector.findHands(img)
    finger_count = detector.fingersUp(hands[0]).count(1) if hands else 0

    cv2.putText(img, f"Fingers: {finger_count}", (50, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 2)
    cv2.imshow("🖐 Hand Gesture Notepad Controller", img)

    if finger_count > 0 and finger_count != opened_count:
        subprocess.call(['taskkill', '/F', '/IM', 'notepad.exe'],
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(finger_count):
            os.startfile("notepad.exe")
        opened_count = finger_count

    if finger_count == 0 and opened_count > 0:
        subprocess.call(['taskkill', '/F', '/IM', 'notepad.exe'],
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("✅ Closed all Notepad windows")
        opened_count = 0

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        subprocess.call(['taskkill', '/F', '/IM', 'notepad.exe'],
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        break

cap.release()
cv2.destroyAllWindows()
