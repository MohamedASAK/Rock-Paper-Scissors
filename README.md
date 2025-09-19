# ✊✋✌️ Rock–Paper–Scissors Game (with Hand Gestures)

This project uses **MediaPipe** and **OpenCV** to play the classic **Rock–Paper–Scissors game** in real-time with your webcam.  
It detects your hand gesture (Rock, Paper, or Scissors), compares it with a random computer move, and keeps track of the **scoreboard**.

---

## Features
- Real-time **hand gesture recognition** (Rock, Paper, Scissors).
- Play against the **computer** with random choices.
- **Scoreboard tracking** (Player vs Computer).
- On-screen countdown before each round.
- Game loop with automatic round resets.
- Press `ESC` to exit anytime.

---

## Requirements
- Python 3.7+
- OpenCV (`opencv-python`)
- MediaPipe (`mediapipe`)

Install dependencies:

```sh
pip install opencv-python mediapipe
```

---

## Usage

Run the application:

```sh
python app.py
```

Controls
- Show your gesture (Rock, Paper, or Scissors) during the countdown.
- The computer chooses randomly.
- Results and scores are displayed on the screen.
- Press `s` to start a new round.
- Press `ESC` to exit.

---

## File Structure

```
Rock-Paper-Scissors/
├── app.py    # Main game code
├── README.md      # Project documentation
```

---

## Gameplay
- Rock = Closed fist ✊
- Paper = Open palm ✋
- Scissors = Two fingers ✌️
- The scoreboard at the top shows Player vs Computer wins.