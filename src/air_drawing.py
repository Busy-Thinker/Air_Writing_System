import cv2
import mediapipe as mp
import numpy as np
import os

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

# Increase Camera Resolution
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

canvas = np.zeros((720, 1280, 3), dtype=np.uint8)

prev_x, prev_y = None, None

colors = [(255,255,255), (0,0,255), (0,255,0), (255,0,0)]
color_names = ["WHITE", "RED", "GREEN", "BLUE"]
color_index = 0
draw_color = colors[color_index]

os.makedirs("../output/drawings", exist_ok=True)

def fingers_up(hand):
    fingers = []

    # Thumb
    fingers.append(1 if hand.landmark[4].x < hand.landmark[3].x else 0)

    # Other fingers
    for tip in [8, 12, 16, 20]:
        fingers.append(1 if hand.landmark[tip].y < hand.landmark[tip-2].y else 0)

    return fingers

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:

            mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)
            fingers = fingers_up(hand)

            h, w, _ = frame.shape
            x = int(hand.landmark[8].x * w)
            y = int(hand.landmark[8].y * h)

            # DRAW MODE (Index finger only)
            if fingers == [0,1,0,0,0]:
                if prev_x is not None and prev_y is not None:
                    # 🔥 Thicker stroke for better OCR
                    cv2.line(canvas, (prev_x, prev_y), (x, y), draw_color, 12)
                prev_x, prev_y = x, y

            # STOP DRAWING
            elif fingers == [0,1,1,0,0]:
                prev_x, prev_y = None, None

            # ERASE MODE
            elif fingers == [1,1,0,0,0]:
                cv2.circle(canvas, (x, y), 40, (0,0,0), -1)

            # CLEAR SCREEN
            elif fingers == [0,1,1,1,1]:
                canvas[:] = 0
                prev_x, prev_y = None, None

    else:
        prev_x, prev_y = None, None

    combined = cv2.add(frame, canvas)

    cv2.putText(
        combined,
        f"Color: {color_names[color_index]}",
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        draw_color,
        3
    )

    cv2.imshow("Air Writing", combined)

    key = cv2.waitKey(1) & 0xFF

    # Change color
    if key == ord('c'):
        color_index = (color_index + 1) % len(colors)
        draw_color = colors[color_index]

    # Save drawing
    if key == ord('s'):
        cv2.imwrite("../output/drawings/drawing.png", canvas)
        print("✅ Drawing saved")

    # Exit
    if key == 27:
        break

cap.release()
cv2.destroyAllWindows()
