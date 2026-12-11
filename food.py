from turtle import Turtle
import random

class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("blue")
        self.penup()
        self.speed("fastest")
        self.shapesize(stretch_len=0.5, stretch_wid=0.5)
        self.refresh()

    def refresh(self, occupied_positions=None):
        occupied = {
            (round(x), round(y)) for x, y in (occupied_positions or ())
        }
        for _ in range(25):
            random_x = random.randrange(-260, 280, 20)
            random_y = random.randrange(-260, 260, 20)
            if (random_x, random_y) not in occupied:
                self.goto(random_x, random_y)
                return

        free_cells = [
            (x, y)
            for x in range(-260, 280, 20)
            for y in range(-260, 260, 20)
            if (x, y) not in occupied
        ]
        if free_cells:
            self.goto(random.choice(free_cells))
        else:
            self.goto(random.randrange(-260, 280, 20), random.randrange(-260, 260, 20))