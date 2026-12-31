
# Snake Game, The First Bite
# By @CYX

import turtle
import time
import random

delay = 0.1

# Score
score = 0
high_score = 0

# Set up the screen
wn = turtle.Screen()
wn.title("The First Bite | @CYX")
wn.setup(width=600, height=600)
wn.bgcolor("#102A2A")  # UPDATED: deep teal background
wn.tracer(0)

# NEW: Draw a subtle grid in the background
grid = turtle.Turtle()
grid.speed(0)
grid.hideturtle()
grid.penup()
grid.color("#1B3B38")
grid.pensize(1)

for position in range(-280, 281, 40):
    grid.goto(position, -280)
    grid.pendown()
    grid.goto(position, 280)
    grid.penup()

    grid.goto(-280, position)
    grid.pendown()
    grid.goto(280, position)
    grid.penup()

# NEW: Draw a border around the game area
border = turtle.Turtle()
border.speed(0)
border.hideturtle()
border.penup()
border.color("#3D7164")
border.pensize(4)
border.goto(-280, -280)
border.pendown()

for _ in range(4):
    border.forward(560)
    border.left(90)

border.penup()

# Snake Head
head = turtle.Turtle()
head.speed(0)
head.shape("circle")             # UPDATED: round head
head.color("#40E0D0")            # UPDATED: turquoise
head.shapesize(stretch_wid=1.0, stretch_len=1.0)
head.penup()
head.goto(0, 0)
head.direction = "stop"

# NEW: Add eyes to the snake
eyes = turtle.Turtle()
eyes.shape("circle")
eyes.color("#FFFFFF")
eyes.shapesize(0.25, 0.25)
eyes.penup()
eyes.speed(0)

pupils = turtle.Turtle()
pupils.shape("circle")
pupils.color("#102A2A")
pupils.shapesize(0.12, 0.12)
pupils.penup()
pupils.speed(0)

def update_eyes():
    # Place the eyes in front of the snake's head
    if head.direction == "left":
        eyes.goto(head.xcor() - 5, head.ycor() + 5)
        pupils.goto(head.xcor() - 6, head.ycor() + 5)
        eyes.showturtle()
        pupils.showturtle()
    elif head.direction == "up":
        eyes.goto(head.xcor() - 5, head.ycor() + 6)
        pupils.goto(head.xcor() - 5, head.ycor() + 7)
        eyes.showturtle()
        pupils.showturtle()
    elif head.direction == "down":
        eyes.goto(head.xcor() + 5, head.ycor() - 6)
        pupils.goto(head.xcor() + 5, head.ycor() - 7)
        eyes.showturtle()
        pupils.showturtle()
    elif head.direction == "right":
        eyes.goto(head.xcor() + 5, head.ycor() + 5)
        pupils.goto(head.xcor() + 6, head.ycor() + 5)
        eyes.showturtle()
        pupils.showturtle()
    else:
        eyes.hideturtle()
        pupils.hideturtle()

# Food / Bite
bite = turtle.Turtle()
bite.speed(0)
bite.shape("circle")
bite.color("#FF5B62")            # UPDATED: coral red
bite.shapesize(0.8, 0.8)
bite.penup()
bite.goto(0, 100)

# NEW: Green leaf on the food
leaf = turtle.Turtle()
leaf.speed(0)
leaf.shape("circle")
leaf.color("#9BE564")
leaf.shapesize(0.25, 0.45)
leaf.penup()
leaf.goto(0, 100)

segments = []

# Score display
pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()
pen.penup()
pen.color("#C7F9CC")             # UPDATED: mint text
pen.goto(0, 250)
pen.write(
    "SCORE: 0     BEST: 0",
    align="center",
    font=("Arial", 18, "bold")
)

# Functions
def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    elif head.direction == "down":
        head.sety(head.ycor() - 20)
    elif head.direction == "left":
        head.setx(head.xcor() - 20)
    elif head.direction == "right":
        head.setx(head.xcor() + 20)

def update_score():
    pen.clear()
    pen.write(
        f"SCORE: {score}     BEST: {high_score}",
        align="center",
        font=("Arial", 18, "bold")
    )

def reset_game():
    global score, delay

    time.sleep(0.5)
    head.goto(0, 0)
    head.direction = "stop"
    eyes.hideturtle()
    pupils.hideturtle()

    for segment in segments:
        segment.hideturtle()

    segments.clear()

    score = 0
    delay = 0.1
    update_score()

# Keyboard bindings
wn.listen()
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")

# Main game loop
while True:
    wn.update()

    # Check collision with the border
    if (head.xcor() > 270 or head.xcor() < -270
            or head.ycor() > 270 or head.ycor() < -270):
        reset_game()

    # Keep the food leaf attached to the food
    leaf.goto(bite.xcor() + 5, bite.ycor() + 9)

    # Check collision with the food
    if head.distance(bite) < 20:
        x = random.randint(-13, 13) * 20
        y = random.randint(-11, 11) * 20
        bite.goto(x, y)
        leaf.goto(x + 5, y + 9)

        # Add a new body segment
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("circle")       # UPDATED: round body
        new_segment.color(
            "#8BE28B" if len(segments) % 2 == 0
            else "#45B96B"
        )                                  # UPDATED: alternating greens
        new_segment.shapesize(0.9, 0.9)
        new_segment.penup()
        segments.append(new_segment)

        score += 10
        if score > high_score:
            high_score = score
        update_score()

    # Move body segments from the end backwards
    for index in range(len(segments) - 1, 0, -1):
        x = segments[index - 1].xcor()
        y = segments[index - 1].ycor()
        segments[index].goto(x, y)

    # First segment follows the head
    if segments:
        segments[0].goto(head.xcor(), head.ycor())

    move()
    update_eyes()

    # Check collision with the snake's own body
    for segment in segments:
        if segment.distance(head) < 15:
            reset_game()
            break

    time.sleep(delay)

wn.mainloop()