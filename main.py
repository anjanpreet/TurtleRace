from turtle import Turtle,Screen
import random
screen=Screen()
screen.setup(width=500,height=400)
user_bet=screen.textinput(title="Make your bet",prompt="Which turtle will win the race?")
colors=["red","orange","yellow","green","blue","purple"]
y_positions=[-70,-40,-10,20,50,80]
turtles=[]

for i in range(6):
    tim=Turtle("turtle")
    tim.color(colors[i])
    tim.penup()
    tim.goto(-230,y_positions[i])
    turtles.append(tim)
isRaceOn=False
if user_bet:
    isRaceOn=True
while isRaceOn:
    for turtle in turtles:
        if turtle.xcor()>230:
            isRaceOn=False
            winning_color=turtle.pencolor()
            if winning_color==user_bet:
                print(f"You've won! The {winning_color} turtle is the winner!")
            else:
                print(f"You've lost! The {winning_color} turtle is the winner!")
        rand_distance=random.randint(0,10)
        turtle.forward(rand_distance)

screen.exitonclick()
