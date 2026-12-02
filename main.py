from turtle import *


t1 = Turtle()
t1.color('red')
t1.width(5)
t1.shape('circle')
t1.pendown()
t1.speed(5)

def draw(x, y):
    t1.goto(x, y)

def move(x, y):
    t1.penup()
    t1.goto(x, y)
    t1.pendown()

def setGreen():
    t1.color('green')
def setBlue():
    t1.color('blue')
def setBlack():
    t1.color('black')
def setGrey():
    t1.color('grey')
def setViolet():
    t1.color('violet')
def setYellow():
    t1.color('yellow')

def stepRight():
    t1.goto(t1.xcor() + 5, t1.ycor())
def stepLeft():
    t1.goto(t1.xcor() - 5, t1.ycor()) 
def stepUp():
    t1.goto(t1.xcor(), t1.ycor() + 5)
def stepDown():
    t1.goto(t1.xcor(), t1.ycor() - 5)

def setBegin_fill():
    t1.begin_fill()
def setEnd_fill():
    t1.end_fill()    

scr = t1.getscreen()

scr.listen()
scr.onkey(setGreen, '1')
scr.onkey(setBlue, '2')
scr.onkey(setBlack, '3')
scr.onkey(setGrey, '4')
scr.onkey(setYellow, '5')
scr.onkey(setViolet, '6')

scr.onkey(setBegin_fill, 'z')
scr.onkey(setEnd_fill, 'x')

scr.onkey(stepRight, 'Right')
scr.onkey(stepLeft, 'Left')
scr.onkey(stepUp, 'Up')
scr.onkey(stepDown, 'Down')
scr.onscreenclick(move)
t1.ondrag(draw)
