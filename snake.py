from turtle import Turtle

START_COORDINATES = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake:

    def __init__(self):
        self.segments = []
        self._segment_pool = []
        self.create_snake()
        self.head = self.segments[0]
        self._last_heading = RIGHT

    def create_snake(self):
        for position in START_COORDINATES:
            self.add_snake_segment(position)

    def add_snake_segment(self, position):
        if self._segment_pool:
            timmy = self._segment_pool.pop()
            timmy.goto(position)
            timmy.showturtle()
        else:
            timmy = Turtle()
            timmy.shape("square")
            timmy.color("white")
            timmy.penup()
            timmy.goto(position)
        self.segments.append(timmy)

    def extend_segments(self):
        self.add_snake_segment(self.segments[-1].position())

    def reset_snake_position(self):
        while len(self.segments) > len(START_COORDINATES):
            extra = self.segments.pop()
            extra.hideturtle()
            extra.goto(1000, 1000)
            self._segment_pool.append(extra)

        for segment, position in zip(self.segments, START_COORDINATES):
            segment.goto(position)

        self.head = self.segments[0]
        self.head.setheading(RIGHT)
        self._last_heading = RIGHT

    def move_snake(self):
        for segment in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[segment - 1].xcor()
            new_y = self.segments[segment - 1].ycor()
            self.segments[segment].goto(new_x, new_y)

        self._last_heading = self.head.heading()
        self.head.forward(MOVE_DISTANCE)

    def up(self):
        if self._last_heading != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self._last_heading != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self._last_heading != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self._last_heading != LEFT:
            self.head.setheading(RIGHT)
