import turtle
t=turtle.Turtle()
def ta(size,x,y):
    t.up()
    t.goto(x,y)
    t.down()
    for x in range(3):
        t.fd(size)
        t.rt(120)
ta(400,50,60)
ta(300,100,50)
ta(200,150,40)
ta(100,200,30)
