import turtle
import datetime

# Setup

MOVE_DISTANCE = 20
PEN_SIZE = 3
CURRENT_COLOR = "black"

screen = turtle.Screen()
screen.title("Etch-A-Sketch")
screen.bgcolor("white")
screen.setup(width=800, height=600)

pen = turtle.Turtle()
pen.speed(0)
pen.shape("circle")
pen.width(PEN_SIZE)
pen.color(CURRENT_COLOR)


# Movement Functions
def move_up():
    pen.setheading(90)
    pen.forward(MOVE_DISTANCE)

def move_down():
    pen.setheading(270)
    pen.forward(MOVE_DISTANCE)

def move_left():
    pen.setheading(180)
    pen.forward(MOVE_DISTANCE)

def move_right():
    pen.setheading(0)
    pen.forward(MOVE_DISTANCE)


# Screen Controls
def clear_screen():
    pen.clear()

def reset_position():
    pen.penup()
    pen.home()
    pen.pendown()

def quit_program():
    screen.bye()


# Color Functions
def set_color(color):
    global CURRENT_COLOR
    CURRENT_COLOR = color
    pen.color(color)

def color_black(): set_color("black")
def color_red(): set_color("red")
def color_blue(): set_color("blue")
def color_green(): set_color("green")
def color_purple(): set_color("purple")
def color_orange(): set_color("orange")


# Pen Size Functions
def increase_pen():
    size = pen.pensize()
    pen.pensize(size + 1)

def decrease_pen():
    size = pen.pensize()
    if size > 1:
        pen.pensize(size - 1)


# Save Drawing
def save_drawing():
    filename = datetime.datetime.now().strftime("drawing_%Y%m%d_%H%M%S.eps")
    canvas = screen.getcanvas()
    canvas.postscript(file=filename)
    print(f"Drawing saved as {filename}")


# Keyboard Bindings
screen.listen()

# Arrow keys
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")

# WASD keys
screen.onkey(move_up, "w")
screen.onkey(move_down, "s")
screen.onkey(move_left, "a")
screen.onkey(move_right, "d")

# Controls
screen.onkey(clear_screen, "c")
screen.onkey(reset_position, "r")
screen.onkey(quit_program, "q")

# Pen size
screen.onkey(increase_pen, "+")
screen.onkey(decrease_pen, "-")

# Colors
screen.onkey(color_black, "1")
screen.onkey(color_red, "2")
screen.onkey(color_blue, "3")
screen.onkey(color_green, "4")
screen.onkey(color_purple, "5")
screen.onkey(color_orange, "6")

# Save
screen.onkey(save_drawing, "p")

screen.mainloop()
