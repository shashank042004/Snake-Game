from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Score
import time

sc=Screen()
sc.setup(600,600)
sc.bgcolor("black")
sc.title("Snack Game")
sc.tracer(0)
sc.listen()

snake=Snake()
food=Food()
score=Score()

sc.onkey(snake.left,"Left")
sc.onkey(snake.right,"Right")
sc.onkey(snake.up,"Up")
sc.onkey(snake.down,"Down")

# time_speed=0.1
game_is_on=True
while game_is_on:
    sc.update()
    time.sleep(0.1)
    snake.move()

    #collision detection with food
    if snake.head.distance(food)<15:
        food.refresh()
        score.rewrite()
        snake.extend()
        # time_speed-=0.2

    #collision with wall
    if snake.head.xcor()>280 or snake.head.ycor()>280 or snake.head.ycor()< -280 or snake.head.xcor()<-280:
        game_is_on=False
        score.game_over()

    #detect collision with tail
    for segment in snake.segments:
        if segment==snake.segments[0]:
            continue
        elif snake.head.distance(segment)<10:
            game_is_on=False
            score.game_over()

sc.exitonclick()