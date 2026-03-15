import math
from turtle import *

def draw_heart():
    pen = Pen()
    pen.color("red")
    pen.begin_fill()

    pen.left(140)
    pen.forward(224)

    for _ in range(200):
        pen.right(1)
        pen.forward(2)
                    
    pen.left(120)

    for _ in range(200):
        pen.right(1)
        pen.forward(2)

    pen.forward(224)
    pen.end_fill()

    pen.hideturtle()

def write_text():
    pen = Pen()
    pen.penup()
    pen.goto(hello)  
    pen.color("black")
    pen.write("Nia", font=("Arial", 24, "normal"))
    pen.hideturtle()

if __name__ == "__main__":
    setup(800, 600)
    title("Heart Shape with Turtle Graphics")
    bgcolor("white")

    draw_heart()
    write_text()

done()