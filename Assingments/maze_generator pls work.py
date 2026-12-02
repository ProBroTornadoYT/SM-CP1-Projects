#SM 1 Maze Generator

import turtle
import random


ROWS = 10
COLS = 10
CELL_SIZE = 40


def Initiastion():
    screen = turtle.Screen()
    screen.title("Maze Generator")
    screen.bgcolor("white")
    screen.tracer(0)
    pen = turtle.Turtle()
    pen.speed(0)
    pen.hideturtle()
    return screen, pen


def CREATION(rows, cols):
    grid = [[1 for _ in range(cols)] for _ in range(rows)]
    path_cells = []

    r, c = 0, 0
    grid[r][c] = 0
    path_cells.append((r, c))

    while r < rows - 1 or c < cols - 1:
        if r == rows - 1:
            c += 1  
        elif c == cols - 1:
            r += 1  
        else:

            if random.choice(["down", "right"]) == "down":
                r += 1
            else:
                c += 1

        grid[r][c] = 0
        path_cells.append((r, c))

   
    for r in range(rows):
        for c in range(cols):
            if (r, c) not in path_cells:
                if random.random() < 0.35:
                    grid[r][c] = 1
                else:
                    grid[r][c] = 0

    return grid


def draw_square(pen, x, y, size, color):

    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.fillcolor(color)
    pen.begin_fill()
    for _ in range(4):
        pen.forward(size)
        pen.right(90)
    pen.end_fill()


def draw_maze(pen, grid, cell_size):

    rows = len(grid)
    cols = len(grid[0])

    start_x = -(cols * cell_size) / 2
    start_y = (rows * cell_size) / 2

    for r in range(rows):
        for c in range(cols):
            x = start_x + (c * cell_size)
            y = start_y - (r * cell_size)


            if r == 0 and c == 0:
                color = "green"
            elif r == rows - 1 and c == cols - 1:
                color = "red"
            elif grid[r][c] == 1:
                color = "black"  
            else:
                color = "white"

            draw_square(pen, x, y, cell_size, color)




screen, pen = Initiastion()
maze = CREATION(ROWS, COLS)
draw_maze(pen, maze, CELL_SIZE)
screen.update()
screen.mainloop()
