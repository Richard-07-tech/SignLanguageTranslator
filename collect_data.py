import cv2
import mediapipe as mp
import csv

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
label = "E"
cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    if results.multi_hand_landmarks:
       print("YES HAND FOUND")
    else:
       print("NO HAND")

  

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
          landmarks = []

          key = cv2.waitKey(1)

          if key == ord('s'):
             with open("dataset.csv", "a", newline="") as f:
                 writer = csv.writer(f)
                 writer.writerow([label] + landmarks)
                 print("Sample Saved!")
          for lm in hand_landmarks.landmark:

           landmarks.extend([lm.x, lm.y, lm.z])

        print(len(landmarks))

    mp_draw.draw_landmarks(
             frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )
        
    for id, lm in enumerate(hand_landmarks.landmark):
            print(id, lm.x, lm.y, lm.z)
    cv2.imshow("Hand Tracker", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()

