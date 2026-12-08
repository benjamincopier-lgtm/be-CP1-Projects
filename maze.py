#Benjamin copier maze gen
import turtle
import random

turtle.tracer(0)
turtle.hideturtle()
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
#the two functions are for making walls
def floor_maker(y_cord,x_cord,random_wall):
    turtle.speed(0)
    turtle.penup()
    if random_wall!=1:
        turtle.goto(x_cord,y_cord)
        turtle.pendown()
        turtle.right(180)
        turtle.forward(20)
        turtle.left(180)
        turtle.forward(20)
def wall_maker(y_cord,x_cord,random_wall):
    turtle.speed(0)
    turtle.penup()
    if random_wall!=1:
        turtle.goto(x_cord,y_cord)
        turtle.pendown()
        turtle.left(90)
        turtle.forward(20)
def turtle_path(map,choice):
    if choice == 1:
        t.penup()
        t.hideturtle()
        t.pensize(10)
        t.goto(40,100)
        t.pendown()
        t.pencolor("green")
        t.speed(0)
        t.left(90)
        t.forward(4)
        t.right(180)
        t.forward(4)
        t.pencolor("white")
        t.forward(10)
        t.left(90)
        t.forward(20)
        t.right(90)
        t.forward(40)
        t.right(90)
        t.forward(40)
        t.right(90)
        t.forward(40)
        t.left(90)
        t.forward(20)
        t.left(90)
        t.forward(40)
        t.right(90)
        t.forward(40)
        t.left(90)
        t.forward(40)
        t.left(90)
        t.forward(40)
        t.right(90)
        t.forward(40)
        t.left(90)
        t.forward(60)
        t.right(90)
        t.forward(30)
        t.left(180)
        t.pencolor("red")
        t.speed(0)
        t.left(90)
        t.forward(4)
        t.right(180)
        t.forward(4)
    else:
        t.hideturtle()
        t.penup()
        t.pensize(10)
        t.goto(-70,-30)
        t.pendown()
        t.color("green")
        t.forward(20)
        t.color("white")
        t.forward(60)
        t.left(90)
        t.forward(20)
        t.right(90)
        t.forward(40)
        t.left(90)
        t.forward(60)
        t.left(90)
        t.forward(20)
        t.right(90)
        t.forward(40)
        t.left(90)
        t.forward(20)
        t.right(90)
        t.forward(20)
        t.left(180)
        t.color("red")
        t.forward(10)

i=100
c=-60
while c <=80:
    veno=random.randint(0,4)
    i-=20
    if i<=-60:
        i=100
        c+=20
    floor_maker(i,c,veno)
c=100
i=-60
while i <=80:
    veno=random.randint(0,7)
    c-=20
    if c<=-60:
        c=100
        i+=20
    wall_maker(i,c,veno)
#the next few lines erase any useless outside of the box lines
x=turtle.Turtle()
x.hideturtle()
x.penup()
x.goto(-80,-80)
x.pensize(35)
x.pendown()
x.pencolor("white")
x.forward(200)
x.left(90)
x.forward(200)
x.left(90)
x.forward(200)
x.left(90)
x.forward(200)
i=100
c=-60
t=turtle.Turtle()
shoot=random.randint(0,1)
turtle_path(t,shoot)
turtle.update()
turtle.exitonclick()
mydict=()