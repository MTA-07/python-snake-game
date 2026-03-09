import turtle 
import time
import random

score = 0
highest_score = 0

score_pen = turtle.Turtle()
score_pen.speed(0)
score_pen.shape("square")
score_pen.color("white")
score_pen.penup()
score_pen.hideturtle()
score_pen.goto(0, 260)
score_pen.write("Score: 0 Highest Score: 0", align = "center", font=("Courier", 24, "normal"))


window =turtle.Screen()
window.title("Snake Game")
window.bgcolor("black")
window.setup(width=600, height=600)
window.tracer(0)

head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("white")
head.penup()
head.goto(0, 0)
head.direction = "stop"


food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

tails = []

def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)

    elif head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)

    elif head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)

    elif head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)


window.listen()
window.onkeypress(go_up, "w" or "Up")
window.onkeypress(go_down, "s" or "Down")
window.onkeypress(go_left, "a" or "Left")
window.onkeypress(go_right, "d" or "Right")

window.onkeypress(go_up, "Up")      
window.onkeypress(go_down, "Down")    
window.onkeypress(go_left, "Left")    
window.onkeypress(go_right, "Right")




while True:
    window.update()

    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 240 or head.ycor() < -290:
        time.sleep(1)
        head.goto(0 , 0)
        head.direction = "stop"

        for segment in tails:
            segment.goto(1000, 1000)
        tails.clear()
        score = 0
        score_pen.clear()
        score_pen.write(f"Score: {score} Highest Score: {highest_score}", align = "center", font = ("Courier", 24, "normal"))


    
    
    if head.distance(food) <20:
        x = random.randint(-290, 290)
        y = random.randint(-290, 230)
        food.goto(x , y)

        new_tail = turtle.Turtle()
        new_tail.speed(0)
        new_tail.shape("square")
        new_tail.color("grey")
        new_tail.penup()
        tails.append(new_tail)

        score += 10
        if score > highest_score:
            highest_score = score
        score_pen.clear()
        score_pen.write(f"Score: {score} Highest Score: {highest_score}", align = "center", font = ("Courier", 24,"normal" ))


    for index in range(len(tails)-1, 0, -1):
        x = tails[index -1].xcor()
        y = tails[index -1].ycor()
        tails[index].goto(x, y)
    if len(tails) > 0:
        x = head.xcor()
        y = head.ycor()
        tails[0].goto(x, y)    

    move()

    for segment in tails:
        if segment.distance(head) < 20:
            time.sleep(1)
            head.goto(0 , 0)
            head.direction = "stop"

            for segment in tails:
                segment.goto(1000, 1000)
            tails.clear()
            
            score = 0
            score_pen.clear()
            score_pen.write(f"Score: {score} Highest Score: {highest_score}", align = "center", font = ("Courier", 24, "normal"))

    time.sleep(0.1)



