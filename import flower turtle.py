import turtle

def draw_petal(t, radius, color):
    """
    Draw a single petal using two circular arcs.
    radius: radius of the arcs
    color: petal color
    """
    t.color(color)
    t.fillcolor(color)
    t.begin_fill()
    # Left arc
    t.forward(radius)
    t.left(90)
    t.circle(radius, 60)  # arc
    t.left(120)
    t.circle(radius, 60)  # arc
    t.left(90)
    t.forward(radius)
    t.end_fill()

def draw_sunflower(t, petals=20, petal_radius=120, center_radius=70):
    """
    Draw a sunflower:
    - petals: number of yellow petals around the center
    - petal_radius: approximate length of each petal
    - center_radius: radius of the dark center (sunflower disk)
    """
    yellow = "gold"
    colors = [yellow] * petals  # all petals yellow for a classic sunflower look
    # Draw center (dark disk)
    t.penup()
    t.goto(0, -center_radius)
    t.pendown()
    t.color("saddlebrown")
    t.fillcolor("saddlebrown")
    t.begin_fill()
    t.circle(center_radius)
    t.end_fill()

    angle = 360 / petals
    for i in range(petals):
        t.penup()
        t.goto(0, 0)
        t.setheading(i * angle)
        t.forward(center_radius)  # start just outside the center
        t.pendown()

        # Petal color (sunflower is typically yellow)
        color = colors[i % len(colors)]
        draw_petal(t, petal_radius, color)

        t.penup()
        t.goto(0, 0)
        t.setheading(0)
        t.pendown()

def main():
    window = turtle.Screen()
    window.title("Sunflower with turtle")
    window.bgcolor("black")

    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()

    # Optional: center the flower a bit lower
    t.penup()
    t.goto(0, -20)
    t.pendown()

    # Draw the sunflower
    draw_sunflower(t, petals=20, petal_radius=140, center_radius=70)

    # Keep window open
    turtle.done()

if __name__ == "__main__":
    main()