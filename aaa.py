
import turtle
import math
import random
import time

# Screen setup
screen = turtle.Screen()
screen.setup(1100, 950)
screen.bgcolor("#030008")
screen.title("INFINITE LOVE - N")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

fx = turtle.Turtle()
fx.hideturtle()
fx.speed(0)

# Heart mathematical shape
def heart(scale):
    pts = []
    for i in range(361):
        a = math.radians(i)
        x = 16 * math.sin(a)**3
        y = (13 * math.cos(a)
             - 5 * math.cos(2*a)
             - 2 * math.cos(3*a)
             - math.cos(4*a))
        pts.append((x * scale, y * scale))
    return pts

# Draw heart outline
def draw_heart(scale, color, width):
    pts = heart(scale)
    t.penup()
    t.goto(pts[0])
    t.color(color)
    t.pensize(width)
    t.pendown()

    for p in pts:
        t.goto(p)

    t.penup()

# Neon layers
def heart_glow(scale):
    layers = [
        (scale + 3, "#300014", 15),
        (scale + 2, "#700020", 11),
        (scale + 1, "#c00035", 7),
        (scale, "#ff1744", 4),
        (scale - 0.4, "#ff809b", 2)
    ]

    for s, color, width in layers:
        draw_heart(s, color, width)

# Particles
particles = []

for i in range(90):
    particles.append([
        random.uniform(0, 2 * math.pi),
        random.uniform(180, 330),
        random.uniform(0.5, 2.5),
        random.randint(2, 5)
    ])

# Background stars
stars = []

for i in range(100):
    stars.append((
        random.randint(-520, 520),
        random.randint(-440, 440)
    ))

# Lightning effect
def lightning():
    for i in range(4):
        x = random.randint(-230, 230)
        y = random.randint(-160, 180)

        fx.penup()
        fx.goto(x, y)
        fx.color("#ff1744")
        fx.pensize(2)
        fx.pendown()

        for j in range(6):
            x += random.randint(-15, 15)
            y += random.randint(-18, 18)
            fx.goto(x, y)

        fx.penup()

# Main animation
frame = 0

while True:
    t.clear()
    fx.clear()

    # Background stars
    for x, y in stars:
        t.penup()
        t.goto(x, y)
        t.dot(2, "#6d496d")

    # Love message above heart
    t.penup()
    t.goto(0, 310)
    t.color("#ffd700")
    t.write(
        "I LOVE YOU SO MUCH ❤️",
        align="center",
        font=("Georgia", 25, "bold")
    )

    # Heart beating
    pulse = 13 + 0.5 * math.sin(frame * 0.18)
    heart_glow(pulse)

    # Golden N in the center
    t.penup()
    t.goto(0, -60)
    t.color("#ffd700")
    t.write(
        "N",
        align="center",
        font=("Georgia", 105, "bold")
    )

    # Golden moving particles
    for p in particles:
        p[0] += 0.025

        x = math.cos(p[0]) * p[1]
        y = math.sin(p[0]) * p[1] * 0.7

        t.penup()
        t.goto(x, y)
        t.dot(p[3], "#ffd700")

    # Lightning
    if frame % 5 == 0:
        lightning()

    # Romantic messages below heart
    t.penup()
    t.goto(0, -285)
    t.color("#ffd700")
    t.write(
        "Some hearts are meant to beat together forever.",
        align="center",
        font=("Georgia", 16, "italic")
    )

    t.goto(0, -320)
    t.color("#ff80ab")
    t.write(
        "You are my favorite feeling",
        align="center",
        font=("Georgia", 17, "italic")
    )

    screen.update()

    frame += 1
    time.sleep(0.04)
