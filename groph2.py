import turtle

# Setup
t = turtle.Turtle()
s = turtle.Screen()
s.bgcolor('black')
t.pencolor('red')
t.speed(0)

# Pattern Drawing
for i in range(500):
    t.forward(i)
    t.left(250) # 120 degree er poriborte 121 dile pattern ti ghure ghure sundor hoy
    
# Turtle hide kora
t.hideturtle()
turtle.done()