import turtle

turtle.setup(600, 600)
turtle.bgcolor("black")
turtle.speed(0)
turtle.pensize(2)
turtle.color("cyan")
turtle.hideturtle()

for x in range(20, 220, 20):
    turtle.penup()
    turtle.goto(0, -x)
    turtle.pendown()
    turtle.circle(x)

turtle.done()