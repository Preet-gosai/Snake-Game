from tkinter import TclError
from turtle import Screen, Terminator
import time
from food import Food
from snake import Snake
from score_board import ScoreBoard

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)
screen.listen()

my_snake = Snake()
food = Food()
food.refresh([segment.position() for segment in my_snake.segments])
score = ScoreBoard()

game_is_on = True


def stop_game():
    global game_is_on
    game_is_on = False


screen.getcanvas().winfo_toplevel().protocol("WM_DELETE_WINDOW", stop_game)

screen.onkey(key="Up", fun=my_snake.up)
screen.onkey(key="Down", fun=my_snake.down)
screen.onkey(key="Left", fun=my_snake.left)
screen.onkey(key="Right", fun=my_snake.right)

try:
    while game_is_on:
        screen.update()
        time.sleep(0.1)
        my_snake.move_snake()

        if my_snake.head.distance(food) < 15:
            my_snake.extend_segments()
            food.refresh([segment.position() for segment in my_snake.segments])
            score.increase_score()

        # Detects the collision with the wall
        hit_wall = (
            my_snake.head.xcor() > 280
            or my_snake.head.xcor() < -280
            or my_snake.head.ycor() > 280
            or my_snake.head.ycor() < -280
        )
        hit_body = any(my_snake.head.distance(segment) < 10 for segment in my_snake.segments[1:])
        if hit_wall or hit_body:
            my_snake.reset_snake_position()
            score.reset_score()
except (Terminator, TclError):
    pass
