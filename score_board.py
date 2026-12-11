from pathlib import Path
from turtle import Turtle

DATA_FILE = Path(__file__).resolve().parent / "data"


def read_file():
    try:
        content = DATA_FILE.read_text(encoding="utf-8").strip()
        return int(content) if content else 0
    except (FileNotFoundError, ValueError):
        return 0


def write_file(high_score_value):
    DATA_FILE.write_text(str(high_score_value), encoding="utf-8")


class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = read_file()
        self.pencolor("white")
        self.penup()
        self.goto(0, 260)
        self.update_score()
        self.hideturtle()

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align="center", font=("Arial", 20, "normal"))

    def increase_score(self):
        self.score += 1
        self.update_score()

    def reset_score(self):
        if self.score > self.high_score:
            self.high_score = self.score
            write_file(self.high_score)
        self.score = 0
        self.update_score()

    def update_score(self, score=None):
        if score is not None:
            self.score = score
        self.clear()
        self.write(f"Score: {self.score}, High Score: {self.high_score}", align="center", font=("Arial", 20, "normal"))

