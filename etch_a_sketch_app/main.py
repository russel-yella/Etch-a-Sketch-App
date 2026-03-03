import turtle

screen = turtle.Screen()
screen.title("Etch A Sketch - Python Version")
screen.bgcolor("white")

pen = turtle.Turtle()
pen.color("black")
pen.speed(0)
pen.width(2)

move_distance = 20

# Movement functions
def move_up():
    pen.setheading(90)
    pen.forward(move_distance)

def move_down():
    pen.setheading(270)
    pen.forward(move_distance)

def move_left():
    pen.setheading(180)
    pen.forward(move_distance)

def move_right():
    pen.setheading(0)
    pen.forward(move_distance)

def clear_screen():
    pen.clear()
    pen.penup()
    pen.home()
    pen.pendown()

def quit_program():
    screen.bye()

# Keyboard bindings
screen.listen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.onkey(clear_screen, "c")
screen.onkey(quit_program, "q")

screen.mainloop()