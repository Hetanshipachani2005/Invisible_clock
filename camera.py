import cv2
import numpy as np

cap = cv2.VideoCapture(1)              # the camera number that worked for you
if not cap.isOpened():
    raise SystemExit("Could not open camera")

# Sliders to tune the cloth color live
def nothing(x):
    pass

cv2.namedWindow("controls")
cv2.createTrackbar("H low",  "controls", 35, 179, nothing)
cv2.createTrackbar("H high", "controls", 85, 179, nothing)
cv2.createTrackbar("S low",  "controls", 80, 255, nothing)
cv2.createTrackbar("V low",  "controls", 50, 255, nothing)

kernel = np.ones((5, 5), np.uint8)

while True:
    ok, frame = cap.read()
    if not ok:
        break
    frame = cv2.flip(frame, 1)

    # Convert to HSV and find the cloth color
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower = np.array([cv2.getTrackbarPos("H low", "controls"),
                      cv2.getTrackbarPos("S low", "controls"),
                      cv2.getTrackbarPos("V low", "controls")])
    upper = np.array([cv2.getTrackbarPos("H high", "controls"), 255, 255])
    mask = cv2.inRange(hsv, lower, upper)

    # Clean up the mask
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=2)
    mask = cv2.dilate(mask, kernel, iterations=1)

    cv2.imshow("camera", frame)
    cv2.imshow("mask", mask)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
