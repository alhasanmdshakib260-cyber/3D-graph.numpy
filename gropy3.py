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

# "Md Shakib Al Hasan" likhar ongsho
t.penup()
t.goto(0, -15) # Likha-ti center-e anar jonno position adjust kora
t.pencolor('blue') # Namti sadha ronge fute uthbe
t.write("MD SHAKIB AL HASAN", align="center", font=("Arial", 20, "bold"))

# Turtle hide kora
t.hideturtle()
turtle.done()