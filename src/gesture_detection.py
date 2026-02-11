import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7,
                       min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

# 🔥 Increase camera resolution
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

def fingers_up(hand):
    fingers = []

    fingers.append(1 if hand.landmark[4].x < hand.landmark[3].x else 0)

    for tip in [8, 12, 16, 20]:
        fingers.append(1 if hand.landmark[tip].y < hand.landmark[tip-2].y else 0)

    return fingers

while True:
    ret, frame = cap.read()
    if not ret:
        print("Camera not working")
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    gesture = "NO HAND"

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)
            fingers = fingers_up(hand)

            if fingers == [0,1,0,0,0]:
                gesture = "INDEX (DRAW)"
            elif fingers == [0,1,1,0,0]:
                gesture = "INDEX + MIDDLE (STOP)"
            elif fingers == [1,1,0,0,0]:
                gesture = "INDEX + THUMB (ERASE)"
            elif fingers == [0,1,1,1,1]:
                gesture = "OPEN PALM (CLEAR)"

    cv2.putText(frame, gesture, (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    cv2.imshow("Gesture Detection", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
