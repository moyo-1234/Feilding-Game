import pgzrun
from random import randint


TITLE = "Fielder Game"
WIDTH = 750
HEIGHT = 375
misses = 0
base_value = 2
score = 0

message = "TRY"

ball = Actor("ball")
ball.pos = 50,50

def draw():
    screen.clear()
    screen.blit(("bg"),(0,0))
    ball.draw() 
    screen.draw.text(message , center = (400 , 10) , fontsize = 30) 
    if misses > base_value:
     screen.draw.text("You got "+str(score)+" Catches" , center = (375 , 200) , fontsize = 30, color = "Black")

    
     


def place_ball ():
    ball.x = randint(50, WIDTH-50)
    ball.y = randint(50, HEIGHT-50)

#click --> mouse event
def on_mouse_down(pos):

    global message,score,misses
    if ball.collidepoint(pos):
        message = "nice"

        place_ball()
        score = score + 1
    else:
        message = "You missed it"
        misses = misses + 1




place_ball()
pgzrun.go()

