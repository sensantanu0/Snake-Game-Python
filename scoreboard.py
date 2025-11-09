from turtle import Turtle

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score=0
        self.color("white")
        self.penup()
        self.goto(0,220)
        self.hideturtle()
        arg = "Score: "+ str(self.score)
        self.write(arg,align="Center",font=("Arial",18,"normal"))

    def increase_score(self):
        self.score+=1
        self.clear()
        arg = "Score: "+ str(self.score)
        self.write(arg, align="Center", font=("Arial", 18, "normal"))

    def game_stop(self):
        # self.clear()
        self.goto(0,0)
        self.write("GAME OVER", align="Center", font=("Arial", 24, "normal"))
