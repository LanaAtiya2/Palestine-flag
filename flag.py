import turtle

t = turtle.Turtle()
colors = ["black", "white", "green"]

for color in colors:
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(200)
        t.right(90)
        t.forward(50)
        t.right(90)
    t.end_fill()

    t.penup()
    t.right(90)
    t.forward(50)
    t.left(90)
    t.pendown()


t.penup()
t.left(90)
t.forward(150)
t.right(90)
t.pendown()

t.fillcolor("red")
t.begin_fill()

t.right(45)
t.forward(106) 

t.right(90)
t.forward(106)

t.right(135)
t.forward(150)

t.end_fill()

turtle.done()
