import turtle  # this imports a library called "turtle". A library is (typically someone else's) python code, that you can use in your own program.
import random

def demo():  # demonstration of basic turtle commands
    tom.speed(1)  # fastest: 10, slowest: 1
    for x in range(8):  # do the following for x = 0, 1, 2, 3, 4, 5, 6, 7
        tom.forward(50)  # move 50 pixels
        tom.left(45)  # turn 45 degrees left
        print(f'Tom is now at {tom.position()}, x-value: {tom.position()[0]=:.2f}, y-value: {tom.position()[1]=:.2f}')
    tom.penup()  # do not draw while moving from now on
    tom.forward(100)
    tom.pendown()  # draw while moving from now on
    tom.circle(50)  # draw a circle with radius 50
    tom.pencolor("red")  # draw in red
    tom.right(90)  # turn 90 degrees right
    tom.forward(120)
    tom.right(-90)  # turning -90 degrees right is the same as turning +90 degrees left
    tom.forward(120)
    tom.goto(-100, -200)  # move to coordinates -100, -200  (0, 0 is the middle of the screen)
    tom.home()  # return to the original position in the middle of the window


# Move to defined point
def move_to(x: tuple[int | float] | int | float, y: int = None, draw: bool = False, color: str = "black"):
    if draw:
        tom.color(color)
    else:
        tom.penup()

    if y is None:
        tom.goto(x)
    else:
        tom.goto(x, y)

    tom.pendown()


# Draw any polygon with given side length and amount of sides
def draw_shape(size: int, sides: int, color: str = "black", fill: bool = False):
    tom.pencolor(color)
    if fill:
        tom.begin_fill()
    for _ in range(sides):
        tom.forward(size)
        tom.left(360 / sides)
    if fill:
        tom.end_fill()


# Draw a circle with a given radius
def draw_circle(radius: int, color: str = "black"):
    tom.pencolor(color)
    tom.circle(radius)


# Draw a rectangle with given width and heigth
def draw_rectangle(width: int, heigth: int, color: str = "black", fill: bool = False):
    tom.pencolor(color)
    if fill:
        tom.begin_fill()

    for i in range(4):
        if i % 2 == 0:
            tom.forward(width)
        else:
            tom.forward(heigth)
        tom.left(90)
    if fill:
        tom.end_fill()


def draw_many_squares(amount: int, size: int, distance: int, color: str = "black", fill: Bool = False):
    for _ in range(amount):
        draw_shape(size, 4, color, fill)
        tom.forward(size + distance)


# Draws a circle with a given start radius, then draws a larger circle around it with a given step, a given amount of times
def draw_many_circles(amount, start_radius, step, color: str = "black"):
    current_radius = start_radius
    for _ in range(amount):
        draw_circle(current_radius, color)
        current_radius += step
        coords = tom.pos()
        move_to(coords[0], coords[1] - step)


def draw_grid(rows: int, columns: int, size: int, color: str = "black"):
    start_coords = tom.pos()
    y_coord = start_coords[1]
    for row in range(rows):
        draw_many_squares(rows, size, 0, color)
        y_coord -= size
        move_to(start_coords[0], y_coord)


def draw_house(size: int, color: str = "black"):
    draw_shape(size, 4, color)
    coords = tom.pos()
    move_to(coords[0], coords[1] + size)
    draw_shape(size, 3, color)


def draw_spiral_square_pattern(heigth: int, spirals: int, color: str = "black"):
    tom.setheading(180)
    width = heigth * 2
    for _ in range(spirals):
        for _ in range(4):
            tom.left(90)
            draw_rectangle(width, heigth, color=color, fill=True)
            tom.forward(width)
            width += heigth

    tom.setheading(0)


def draw_star_polygon(size: int, color: str = "black"):
    tom.pencolor(color)
    for _ in range(5):
        tom.forward(size)
        tom.right(144)


def draw_cool_shape(radius: int, amount: int):
    colors = ["blue", "red", "orange", "purple", "green"]

    for _ in range(amount):
        tom.pencolor(random.choice(colors))
        for _ in range(2):
            tom.circle(radius, 90)
            tom.circle(radius // 2, 90)
        tom.right(360 / amount)

tom = turtle.Turtle()  # create an object named tom of type Turtle
tom.shape("turtle")  # make Tom look like a turtles
tom.speed(10)

draw_cool_shape(50, 5)
move_to(0, -250)
draw_many_circles(3, 10, 5)
move_to(0, 250)
draw_grid(3, 3, 20)
move_to(-250, 0)
draw_house(20, color="red")
move_to(150, 20)
draw_spiral_square_pattern(10, 3)
move_to(-150, -150)
draw_star_polygon(50)
turtle.done()  # keep the turtle window open after the program is done
