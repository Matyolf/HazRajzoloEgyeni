import turtle

i = 0

turtle.speed(11)
turtle.pensize(2)
turtle.color("black")

while i < 4:
    turtle.forward(100)
    turtle.right(90)
    i += 1

turtle.left(45)
turtle.forward(70)
turtle.right(90)
turtle.forward(70)

turtle.done()