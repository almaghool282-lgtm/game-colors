import turtle
t = turtle.Turtle()
t.speed(0)
colors = ["red", "blue", "green", "purple"]
for i in range(36):
    t.color(colors[i % 4])
    for j in range(4):
        t.forward(100)
        t.left(90)
    t.left(20)
turtle.done()