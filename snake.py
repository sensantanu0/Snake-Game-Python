from tkinter.constants import RIGHT
from turtle import Turtle,Screen
from xml.dom.xmlbuilder import DOMEntityResolver

start_position = [(0,0),(-20,0),(-40,0)]
Up=90
Down=270
Right=0
Left=180

class Snake:
    def __init__(self):
        self.new_snake=[]
        self.create_snake()
        self.head = self.new_snake[0]

    def create_snake(self):
        for position in start_position:
            self.add_segment(position)

        # Create a snake with 3 blocks
    def add_segment(self,position):
            t_snake = Turtle("square")
            t_snake.color("white")
            t_snake.penup()
            t_snake.goto(position)
            self.new_snake.append(t_snake)

    def extend(self):
        self.add_segment(self.new_snake[-1].position())




    def move(self):
        for seg_num in range(len(self.new_snake)-1,0,-1):
            new_x=self.new_snake[seg_num-1].xcor() #set x cordinate of last snake to next snake
            new_y=self.new_snake[seg_num-1].ycor() #set y cordinate of last snake to next snake
            self.new_snake[seg_num].goto(new_x,new_y)
        self.new_snake[0].fd(20) # Move the first snake segment to direct the remaining blocks
        # self.new_snake[0].left(90)

    # Define function to move the snake per key movement
    def up(self):
        if self.head.heading()!=Down:
            self.head.setheading(Up) #head North

    def down(self):
        if self.head.heading()!=Up:
            self.head.setheading(Down)  # head North

    def right(self):
        if self.head.heading()!=Left:
            self.head.setheading(Right)  # head North

    def left(self):
        if self.head.heading()!=Right:
            self.head.setheading(Left)  # head North






