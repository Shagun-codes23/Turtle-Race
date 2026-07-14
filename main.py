
from turtle import Turtle, Screen
import random

race_on = False
screen = Screen()
screen.setup(width=500, height=400)
bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter the color:")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
y_value = [-70, -40, -10, 20, 50, 80]
turtles = []

for t_index in range(0, 6):
    fiz = Turtle(shape="turtle")
    fiz.color(colors[t_index])
    fiz.penup()
    fiz.goto(x=-230, y=y_value[t_index])
    turtles.append(fiz)

if bet:
    race_on = True

while race_on:

    for turtle in turtles:
        if turtle.xcor() > 230:
           race_on = False
           winning_color = turtle.pencolor()
           if winning_color == bet:
              print(f"You've won! The {winning_color} turtle is the winner")
           else:
              print(f"You've lost! The {winning_color} turtle is the winner")
        distance = random.randint(0, 10)
        turtle.forward(distance)

screen.exitonclick()