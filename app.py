import cv2
import mediapipe as mp
import random
import time

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Rock-Paper-Scissors gestures
gestures = ["Rock", "Paper", "Scissors"]

def get_hand_gesture(landmarks):
    """Classify hand gesture as Rock, Paper, or Scissors"""
    fingers = []
    fingers.append(landmarks[4].x < landmarks[3].x)  # Thumb
    for tip in [8, 12, 16, 20]:
        fingers.append(landmarks[tip].y < landmarks[tip - 2].y)

    if fingers == [0, 0, 0, 0, 0]:
        return "Rock"
    elif fingers == [1, 1, 1, 1, 1]:
        return "Paper"
    elif fingers[1] and fingers[2] and not fingers[3] and not fingers[4]:
        return "Scissors"
    else:
        return "Unknown"

cap = cv2.VideoCapture(0)

# Game state
game_running = False
round_over = False
start_time = None
countdown = 3
user_choice = None
comp_choice = None
winner = None

# Scoreboard
player_score = 0
computer_score = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    gesture = "Unknown"
    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            gesture = get_hand_gesture(hand_landmarks.landmark)

    # Always show scoreboard
    cv2.putText(frame, f"Player: {player_score}", (50, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 0), 3)
    cv2.putText(frame, f"Computer: {computer_score}", (300, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)

    # Game loop
    if game_running and not round_over:
        elapsed = time.time() - start_time
        remaining = countdown - int(elapsed)

        if remaining > 0:
            cv2.putText(frame, f"Show your move in: {remaining}", (50, 100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 255), 3)
        else:
            if user_choice is None and gesture in gestures:
                user_choice = gesture
                comp_choice = random.choice(gestures)

                # Decide winner
                if user_choice == comp_choice:
                    winner = "Draw"
                elif (user_choice == "Rock" and comp_choice == "Scissors") or \
                     (user_choice == "Paper" and comp_choice == "Rock") or \
                     (user_choice == "Scissors" and comp_choice == "Paper"):
                    winner = "You Win!"
                    player_score += 1
                else:
                    winner = "Computer Wins!"
                    computer_score += 1

                round_over = True
                round_end_time = time.time()

    # After round ends, show result for 3 seconds
    if round_over:
        cv2.putText(frame, f"Your Move: {user_choice}", (50, 180),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 0), 3)
        cv2.putText(frame, f"Computer: {comp_choice}", (50, 230),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
        cv2.putText(frame, f"Result: {winner}", (50, 300),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 4)

        if time.time() - round_end_time > 3:
            game_running = False
            round_over = False
            user_choice = None
            comp_choice = None
            winner = None

    if not game_running and not round_over:
        cv2.putText(frame, "Press 's' to Start a Round", (50, h - 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)

    cv2.imshow("Rock-Paper-Scissors", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == 27:  # ESC to quit
        break
    elif key == ord('s') and not game_running:
        game_running = True
        start_time = time.time()

cap.release()
cv2.destroyAllWindows()