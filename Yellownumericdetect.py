import cv2
import numpy as np

cap = cv2.VideoCapture(1)

# range dasar yellow (filter awal)
lower_yellow = np.array([20,100,100])
upper_yellow = np.array([35,255,255])

def classify_yellow(b_value):

    if b_value < 170:
        return "Yellow-80"
    elif b_value < 190:
        return "Yellow-90"
    else:
        return "Yellow-100"


while True:

    ret, frame = cap.read()
    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)

    mask = cv2.inRange(hsv, lower_yellow, upper_yellow)

    contours,_ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for contour in contours:

        area = cv2.contourArea(contour)

        if area > 500:

            x,y,w,h = cv2.boundingRect(contour)

            cx = x + w//2
            cy = y + h//2

            L,A,B = lab[cy,cx]

            yellow_class = classify_yellow(B)

            cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,255),2)

            cv2.putText(frame,
                        f"{yellow_class}",
                        (x,y-20),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.5,
                        (0,255,255),
                        1)

            cv2.putText(frame,
                        f"L:{L} A:{A} B:{B}",
                        (x,y-5),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.45,
                        (255,255,255),
                        1)

            cv2.circle(frame,(cx,cy),4,(0,0,255),-1)

    cv2.imshow("Mask Yellow",mask)
    cv2.imshow("Yellow Detail Detection",frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()