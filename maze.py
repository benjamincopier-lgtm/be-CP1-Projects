#Benjamin copier maze gen
import turtle
import random
import time
turtle.hideturtle()
turtle.goto(-60,-60)
turtle.left(90)
turtle.forward(120)
def crack(y_cord,x_cord,random_wall):
    turtle.speed(2)
    turtle.penup()

    if random_wall==1:
        turtle.goto(x_cord,y_cord)
        time.sleep(3)
        turtle.pendown()
        turtle.right(90)
        turtle.forward(20)
        turtle.left(90)
        turtle.forward(20)

i=-60
c=-60
while i<=60 and c <=60:
    i+=20
    c+=20
    veno=random.randint(0,1)
    crack(i,c,veno)




turtle.exitonclick()