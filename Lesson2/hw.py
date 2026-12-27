import pgzrun
import random

WIDTH = 400
HEIGHT = 400

TITLE = "Circle pattern"

r = random.randint(50, 180)

def draw():
    screen.fill("black")
    radius = 190
    g = 255
    b = 40
    for i in range(35):
        screen.draw.circle((200, 200), radius, (r, g, b))
        radius = radius - 5
        g = g - 7
        b = b + 6

pgzrun.go()