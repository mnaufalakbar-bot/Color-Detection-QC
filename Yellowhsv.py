import cv2
import numpy as np

cap = cv2.VideoCapture(1)

# range dasar yellow
lower_yellow = np.array([20,100,100])
upper_yellow = np.array([35,255,255])

def classify_yellow(h,s,v,B):

    # validasi HSV dulu
    if h < 22:
        tone = "Yellow-Greenish"
    elif h > 32:
        tone = "Yellow-Orange"
    else:
        tone = "Pure-Yellow"

    # klasifikasi level pakai LAB
    if B < 170:
        level = "80"
    elif B < 190:
        level = "90"
    else:
        level = "100"

    return f"{tone}-{level}"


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

            H,S,V = hsv[cy,cx]
            L,A,B = lab[cy,cx]

            yellow_class = classify_yellow(H,S,V,B)

            cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,255),2)

            cv2.putText(frame,
                        f"{yellow_class}",
                        (x,y-25),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.5,
                        (0,255,255),
                        1)

            cv2.putText(frame,
                        f"H:{H} S:{S} V:{V}",
                        (x,y-10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.45,
                        (255,255,255),
                        1)

            cv2.putText(frame,
                        f"L:{L} A:{A} B:{B}",
                        (x,y+10),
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