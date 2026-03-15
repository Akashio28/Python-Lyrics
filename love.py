import turtle

# Set up the screen
turtle.bgcolor("black")
screen = turtle.Screen()
screen.title("Heart Shape")

# Create a turtle for drawing the heart
heart_turtle = turtle.Turtle()
heart_turtle.shape("turtle")
heart_turtle.speed(1)  # Moderate speed
heart_turtle.color("red")

# Start drawing the heart shape
heart_turtle.begin_fill()  # Optional: Begin filling the heart with color

# Move turtle to starting position
heart_turtle.penup()
heart_turtle.goto(0, -100)
heart_turtle.pendown()

# Draw the left curve of the heart
heart_turtle.left(50)
heart_turtle.circle(50, 200)
heart_turtle.right(140)
heart_turtle.circle(50, 200)

# Draw the bottom point of the heart
heart_turtle.forward(133)

heart_turtle.end_fill()  # Optional: End filling the heart with color
pen.write("Nia", font=("Arial", 24, "normal"))
turtle.done()  # Keep the window open until it's clicked













