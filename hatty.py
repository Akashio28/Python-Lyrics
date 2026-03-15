import turtle

# Inisialisasi turtle
t = turtle.Turtle()
turtle.bgcolor("white")
t.color("red")
t.speed(2)

# Mulai menggambar hati
t.begin_fill()
t.left(50)
t.forward(133)
t.circle(50, 200)
t.right(140)
t.circle(50, 200)
t.forward(133)
t.end_fill()

# Menyembunyikan turtle
t.hideturtle()

# Menahan layar agar tidak langsung tertutup
turtle.done()
