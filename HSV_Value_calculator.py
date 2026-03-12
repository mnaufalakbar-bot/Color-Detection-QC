import cv2
import numpy as np

def update_hsv_values(*args):
    global lower_hue, lower_saturation, lower_value, upper_hue, upper_saturation, upper_value
    lower_hue = cv2.getTrackbarPos("Lower Hue", "HSV")
    lower_saturation = cv2.getTrackbarPos("Lower Saturation", "HSV")
    lower_value = cv2.getTrackbarPos("Lower Value", "HSV")
    upper_hue = cv2.getTrackbarPos("Upper Hue", "HSV")
    upper_saturation = cv2.getTrackbarPos("Upper Saturation", "HSV")
    upper_value = cv2.getTrackbarPos("Upper Value", "HSV")

lower_hue = 0
lower_saturation = 100
lower_value = 100
upper_hue = 10
upper_saturation = 255
upper_value = 255

cap = cv2.VideoCapture(1)

cv2.namedWindow("HSV")

cv2.createTrackbar("Lower Hue", "HSV", lower_hue, 179, update_hsv_values)
cv2.createTrackbar("Lower Saturation", "HSV", lower_saturation, 255, update_hsv_values)
cv2.createTrackbar("Lower Value", "HSV", lower_value, 255, update_hsv_values)
cv2.createTrackbar("Upper Hue", "HSV", upper_hue, 179, update_hsv_values)
cv2.createTrackbar("Upper Saturation", "HSV", upper_saturation, 255, update_hsv_values)
cv2.createTrackbar("Upper Value", "HSV", upper_value, 255, update_hsv_values)

while True:
    ret, frame = cap.read()
    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower_range = np.array([lower_hue, lower_saturation, lower_value])
    upper_range = np.array([upper_hue, upper_saturation, upper_value])
    mask = cv2.inRange(hsv_frame, lower_range, upper_range)
    cv2.imshow("Mask", mask)
    cv2.imshow("ProjectGurukul", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
