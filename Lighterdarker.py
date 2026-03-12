import cv2
import numpy as np

def update_values(*args):
    global lower_hue, upper_hue, lower_val, upper_val

    lower_hue = cv2.getTrackbarPos("Lower Hue", "HSV")
    upper_hue = cv2.getTrackbarPos("Upper Hue", "HSV")
    lower_val = cv2.getTrackbarPos("Lower Brightness", "HSV")
    upper_val = cv2.getTrackbarPos("Upper Brightness", "HSV")


lower_hue = 0
upper_hue = 179
lower_val = 50
upper_val = 255

cap = cv2.VideoCapture(1)

cv2.namedWindow("HSV")

cv2.createTrackbar("Lower Hue", "HSV", lower_hue, 179, update_values)
cv2.createTrackbar("Upper Hue", "HSV", upper_hue, 179, update_values)
cv2.createTrackbar("Lower Brightness", "HSV", lower_val, 255, update_values)
cv2.createTrackbar("Upper Brightness", "HSV", upper_val, 255, update_values)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lower_range = np.array([lower_hue, 0, lower_val])
    upper_range = np.array([upper_hue, 255, upper_val])

    mask = cv2.inRange(hsv_frame, lower_range, upper_range)

    cv2.imshow("Mask", mask)
    cv2.imshow("Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()