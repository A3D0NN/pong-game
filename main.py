from turtle import Screen
from paddle import Paddle
from scoreboard import Scoreboard
from ball import Ball
import time

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong")
screen.listen()
screen.tracer(0)

paddle_r = Paddle(350, 0)
paddle_l = Paddle(-350, 0)
ball = Ball()
scoreboard_r = Scoreboard((200, 260))
scoreboard_l = Scoreboard((-200, 260))


screen.onkey(paddle_r.up, "Up")
screen.onkey(paddle_r.down, "Down")
screen.onkey(paddle_l.up, "w")
screen.onkey(paddle_l.down, "s")



game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(ball.move_speed)
    ball.move_forwards()
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce()
    elif ball.distance(paddle_r) < 50 and ball.xcor() > 320 or ball.distance(paddle_l) < 50 and ball.xcor() < -320:
        ball.bounce_2()
    if ball.xcor() == 380:
        scoreboard_l.increase_score()
        ball.reset()
    elif ball.xcor() == -380:
        scoreboard_r.increase_score()
        ball.reset()




screen.exitonclick()