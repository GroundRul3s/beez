import pgzrun 
import random

HEIGHT = 500
WIDTH = 600 

score = 0

TITLE = "beez"

bee = Actor("bee")
bee.pos = 100,100
flower = Actor("flower")
flower.pos = 200,100

def draw():
    screen.blit("background",(0,0))
    bee.draw()
    flower.draw()
    screen.draw.text(score)
    update()

def place_flower():
    flower.x = random.randint(50,WIDTH - 50)
    flower.y = random.randint(50,HEIGHT - 50)

def update():
    if keyboard.a:
        bee.x = bee.x - 2
    elif keyboard.d:
        bee.x = bee.x + 2
    elif keyboard.w:
        bee.y = bee.y - 2
    elif keyboard.s:
        bee.y = bee.y + 2
    collect = bee.colliderect(flower)
    if collect:
        place_flower()
        score = score + 10




pgzrun.go()