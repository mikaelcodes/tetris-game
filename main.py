import turtle
import turtle as t
import time

# -----------------------------
# 1) Basic window configuration
# -----------------------------
WINDOW_WIDTH  = 400
WINDOW_HEIGHT = 600
t.setup(WINDOW_WIDTH, WINDOW_HEIGHT)
t.bgcolor("black")
t.title("Free-Falling L Shape")
t.hideturtle()     # we draw with our own pen moves; no arrow needed
t.tracer(0)        # manual screen updates for smooth animation

CELL_SIZE = 24
FALL_SPEED = 3
FRAME_DELAY = 0.015
L_OFFSETS = [
    (0, 0),
    (0, -1),
    (0, -2),
    (1, -2),
]
SQUARE_OFFSETS = [
    (0,0),
    (0, -1),
    (1, -1),
    (1,0),
]
LINE_OFFSETS = [
    (0,0),
    (1,0),
    (2,0),
    (3,0),
]

def draw_cell(x,y,color='yellow'):
    t.penup()
    t.goto(x*CELL_SIZE,-y*CELL_SIZE)
    t.pendown()
    t.fillcolor(color)


draw_cell(0,0,'red')
draw_cell(1,0,'red')
draw_cell(1,1,'red')





t.done()