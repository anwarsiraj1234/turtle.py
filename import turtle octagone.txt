import turtle

# Ensure color names are consistent (Python recognizes "blue" not "Blue")
colors = ["red", "purple", "blue", "green", "orange", "violet"]

t = turtle.Turtle()
turtle.bgcolor("black")
t.speed(0)

for x in range(360):
    t.pencolor(colors[x % 6])
    t.width(x // 100 + 1)
    t.forward(x)
    t.left(59)

# Keep the window open
turtle.done()