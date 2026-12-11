# Snake Game

## Project Overview
A classic arcade Snake Game built with Python's `turtle` graphics module. You steer a growing snake around a 600x600 arena, collecting food to score points while avoiding collisions with the walls and your own body. High scores are saved locally so you can beat your personal best across sessions.

## Screenshot
![Snake Game Screenshot](screenshots/snake-game.png)

## Features
- **Smooth Frame-Controlled Rendering:** Uses `screen.tracer(0)` with manual `screen.update()` ticks for responsive, flicker-free animation.
- **Persistent High Score:** Automatically loads and saves your highest score to the `data` file relative to the project directory.
- **Grid-Aligned Food Spawning:** Spawns food on a 20px grid that avoids both the scoreboard area and the snake's body segments.
- **Input & Collision Safety:** Prevents accidental 180-degree self-reversals from rapid double-keypresses within a single tick, and resets cleanly on wall or self-collision.
- **Resource-Efficient Reset:** Reuses pooled `Turtle` segments across resets and handles window close events gracefully.

## Tech Stack
- **Language:** Python 3
- **Graphics & GUI:** `turtle` (built-in Python standard library) and `tkinter` (window close handling)
- **Standard Library Modules:** `time`, `random`, `pathlib`
- **Persistence:** Plain-text file (`data`)

## Project Structure
```text
snake-game/
├── main.py            # Game window setup, controls, and main loop
├── snake.py           # Snake movement, growth, turn guard, and segment pooling
├── food.py            # Grid-aligned food spawning
├── score_board.py     # Score display and high-score file persistence
├── data               # Stored high score
└── screenshots/
    └── snake-game.png # Gameplay screenshot
```

## Controls
- **Up / Down / Left / Right** arrow keys to steer the snake

## How to Run
```bash
python main.py
```
