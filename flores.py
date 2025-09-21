import turtle
import random
import time

# Configuración de pantalla
screen = turtle.Screen()
screen.bgcolor("#f7f7f7")
screen.title("Flores Amarillas 🌻💖")

# Crear tortuga principal
drawer = turtle.Turtle()
drawer.speed(0)  # 0 = máximo rápido
drawer.hideturtle()

# Dibujar pétalo
def draw_petal(t, radius, angle, color):
    t.fillcolor(color)
    t.begin_fill()
    t.circle(radius, angle)
    t.left(180 - angle)
    t.circle(radius, angle)
    t.left(180 - angle)
    t.end_fill()

# Dibujar solo el tallo
def draw_stem(x, y, height=120):
    stem = turtle.Turtle()
    stem.hideturtle()
    stem.speed(0)
    stem.color("green")
    stem.pensize(4)

    stem.penup()
    stem.goto(x, y - height)
    stem.pendown()
    stem.setheading(90)
    stem.forward(height)

# Dibujar una flor completa
def draw_flower(x, y, petals=12, size=60):
    draw_stem(x, y, height=size * 1.5)  # tallo

    drawer.penup()
    drawer.goto(x, y)
    drawer.pendown()

    # pétalos
    for _ in range(petals):
        draw_petal(drawer, size, 60, "#FFD700")
        drawer.left(360 / petals)

    # centro de la flor
    drawer.penup()
    drawer.goto(x, y - size * 0.2)
    drawer.pendown()
    drawer.fillcolor("#8B4513")
    drawer.begin_fill()
    drawer.circle(size * 0.2)
    drawer.end_fill()

# Mostrar mensaje al centro
pen = turtle.Turtle()
pen.hideturtle()
pen.color("#8B0000")
pen.penup()
pen.goto(0, 0)
pen.write("Yo sé que no te gustan las naturales,\n"
          "pero no te quedas sin tus flores amarillas 🌻\n"
          "Te amo princesa 💖",
          align="center", font=("Arial", 18, "bold"))

# Generar flores alrededor (rápido)
for _ in range(60):  # cantidad de flores
    while True:
        rand_x = random.randint(-350, 350)
        rand_y = random.randint(-280, 280)

        # Evitar zona del mensaje central
        if not (-220 < rand_x < 220 and -120 < rand_y < 120):
            break

    rand_size = random.randint(35, 65)
    rand_petals = random.randint(8, 16)
    draw_flower(rand_x, rand_y, rand_petals, rand_size)

    time.sleep(0)  # ⚡ rápido (ajusta entre 0.01 y 0.2 según quieras)

screen.mainloop()
