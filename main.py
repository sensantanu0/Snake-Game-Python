import time
from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import random

#initialize classes
screen=Screen()
snake =Snake()
food=Food()
score=Scoreboard()
#define snake properties

screen.title("Snake Game")
screen.bgcolor("black")
screen.setup(width=500,height=500)
screen.tracer(0)
screen.listen()


screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.right, "Right")
screen.onkey(snake.left, "Left")
current_score=0
is_snake = True

while is_snake:
    screen.update()
    time.sleep(0.2)
    snake.move()
    if snake.head.distance(food)<15:
        food.refresh()
        snake.extend()
        score.increase_score()

    #Hit Food
    if snake.head.xcor()>250 or snake.head.xcor()< - 250 or snake.head.ycor()>250 or snake.head.ycor()<-250:
        is_snake = False
        score.game_stop()


    for segment in snake.new_snake[1:]:
        # if segment==snake.head:
        #     pass
        if snake.head.distance(segment)<10:
            is_snake = False
            score.game_stop()


screen.exitonclick()