#Benjamin copier maze gen
import turtle
import random
import time
turtle.hideturtle()
turtle.pen
turtle.pensize(10)
turtle.penup()
turtle.goto(-60,-60)
turtle.pendown()
turtle.left(90)
turtle.forward(160)
turtle.right(90)
turtle.forward(160)
turtle.right(90)
turtle.forward(160)
turtle.right(90)
turtle.forward(160)
def crack(y_cord,x_cord,random_wall):
    turtle.speed(0)
    turtle.penup()
    if random_wall!=1:
        turtle.goto(x_cord,y_cord)
        turtle.pendown()
        turtle.right(180)
        turtle.forward(20)
        turtle.left(180)
        turtle.forward(20)

        


i=100
c=-60
while c <=80:
    veno=random.randint(0,6)
    i-=20
    if i<=-60:
        i=100
        c+=20
    crack(i,c,veno)
turtle.penup()
turtle.goto(40,100)
turtle.pendown()
turtle.pencolor("white")
turtle.right(90)
turtle.forward(20)
turtle.left(180)
turtle.forward(30)
turtle.left(90)
turtle.forward(40)
turtle.right(90)
turtle.forward(40)
turtle.right(90)
turtle.forward(40)
turtle.right(90)
turtle.forward(20)

turtle.exitonclick()