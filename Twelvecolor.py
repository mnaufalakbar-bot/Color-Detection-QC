import cv2
import numpy as np

cap = cv2.VideoCapture(1)

# HSV range untuk warna (black dihapus)
color_ranges = {

"Red":[([0,120,70],[10,255,255]),([170,120,70],[180,255,255])],
"Orange":[([10,120,100],[20,255,255])],
"Yellow":[([20,100,100],[35,255,255])],
"Lime":[([35,80,100],[50,255,255])],
"Green":[([50,80,80],[85,255,255])],
"Cyan":[([85,80,80],[100,255,255])],
"Blue":[([100,80,80],[125,255,255])],
"Purple":[([125,80,80],[145,255,255])],
"Pink":[([145,80,100],[170,255,255])],
"Brown":[([10,100,20],[20,200,150])],
"White":[([0,0,200],[180,40,255])]

}

# klasifikasi detail yellow
def classify_yellow(H,S,V,B):

    if B < 170:
        level = "Yellow-80"
    elif B < 190:
        level = "Yellow-90"
    else:
        level = "Yellow-100"

    if H < 24:
        tone = "Greenish"
    elif H > 30:
        tone = "Orangeish"
    else:
        tone = "Pure"

    return f"{level}-{tone}"


# klasifikasi detail green
def classify_green(H,S,V,A):

    if A > 115:
        level = "Green-80"
    elif A > 100:
        level = "Green-90"
    else:
        level = "Green-100"

    if H < 55:
        tone = "Yellowish"
    elif H > 75:
        tone = "Cyanish"
    else:
        tone = "Pure"

    return f"{level}-{tone}"


# klasifikasi detail blue
def classify_blue(H,S,V,B):

    if B > 120:
        level = "Blue-80"
    elif B > 100:
        level = "Blue-90"
    else:
        level = "Blue-100"

    if H < 105:
        tone = "Cyanish"
    elif H > 120:
        tone = "Purpleish"
    else:
        tone = "Pure"

    return f"{level}-{tone}"


while True:

    ret, frame = cap.read()
    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)

    for color_name, ranges in color_ranges.items():

        mask_total = None

        for lower,upper in ranges:

            lower=np.array(lower)
            upper=np.array(upper)

            mask = cv2.inRange(hsv, lower, upper)

            if mask_total is None:
                mask_total = mask
            else:
                mask_total = cv2.bitwise_or(mask_total, mask)

        contours,_ = cv2.findContours(mask_total, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        for contour in contours:

            area = cv2.contourArea(contour)

            if area > 500:

                x,y,w,h = cv2.boundingRect(contour)

                cx = x + w//2
                cy = y + h//2

                H,S,V = hsv[cy,cx]
                L,A,B = lab[cy,cx]

                label = color_name

                if color_name == "Yellow":
                    label = classify_yellow(H,S,V,B)

                elif color_name == "Green":
                    label = classify_green(H,S,V,A)

                elif color_name == "Blue":
                    label = classify_blue(H,S,V,B)

                cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)

                # tulisan utama lebih kecil
                cv2.putText(frame,
                            label,
                            (x,y-22),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.4,
                            (0,255,255),
                            1)

                # HSV kecil
                cv2.putText(frame,
                            f"H:{H} S:{S} V:{V}",
                            (x,y-8),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.35,
                            (255,255,255),
                            1)

                # LAB kecil
                cv2.putText(frame,
                            f"L:{L} A:{A} B:{B}",
                            (x,y+10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.35,
                            (255,255,255),
                            1)

                cv2.circle(frame,(cx,cy),3,(0,0,255),-1)

        cv2.imshow(f"Mask {color_name}", mask_total)

    cv2.imshow("Color Detail Detection",frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()