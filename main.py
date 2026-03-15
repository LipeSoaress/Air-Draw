import cv2
import mediapipe as mp

cap = cv2.VideoCapture(0)
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils
canvas = None
prev_x, prev_y = 0, 0
smooth_x, smooth_y = 0, 0
smooth_factor = 5
draw_color = (255, 0, 255)

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)

    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    if canvas is None:
        canvas = img.copy() * 0

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            ring_tip = handLms.landmark[16]
            ring_base = handLms.landmark[14]

            pinky_tip = handLms.landmark[20]
            pinky_base = handLms.landmark[18]

            middle_tip = handLms.landmark[12]
            middle_base = handLms.landmark[10]

            index_tip = handLms.landmark[8]
            index_base = handLms.landmark[6]

            ring_up = ring_tip.y < ring_base.y
            pinky_up = pinky_tip.y < pinky_base.y
            middle_up = middle_tip.y < middle_base.y
            index_up = index_tip.y < index_base.y

            all_fingers = index_up and middle_up and ring_up and pinky_up

            h, w, c = img.shape
            cx, cy = int(index_tip.x * w), int(index_tip.y * h)
            smooth_x = prev_x + (cx - prev_x) // smooth_factor
            smooth_y = prev_y + (cy - prev_y) // smooth_factor
        
            if all_fingers:
                canvas = img.copy() * 0
                prev_x, prev_y = 0, 0

            elif index_up and not middle_up:

                if prev_x == 0 and prev_y == 0:
                    prev_x, prev_y = cx, cy
                    smooth_x, smooth_y = cx, cy

                cv2.line(canvas, (prev_x, prev_y), (smooth_x, smooth_y), draw_color, 5)
                prev_x, prev_y = smooth_x, smooth_y

            elif index_up and middle_up:
                if cx < w // 2:
                    draw_color = (255, 0, 0)
                elif cx < 2 * w // 3:
                    draw_color = (0, 225, 0)
                else:
                    draw_color = (0, 0, 225)
            else:
                prev_x, prev_y = 0, 0

            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

        img = cv2.add(img, canvas)

    cv2.imshow("Camera", img)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()