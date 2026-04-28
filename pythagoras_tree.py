from turtle import Turtle, Screen


def pythagoras_tree(t, order, size):
    if order == 0:
        t.forward(size)
        t.backward(size)
    else:
        t.forward(size)

        t.left(45)
        pythagoras_tree(t, order - 1, size * 0.7)
        t.right(45)

        t.right(45)
        pythagoras_tree(t, order - 1, size * 0.7)
        t.left(45)

        t.backward(size)


def draw_tree(order, size=100):
    window = Screen()
    window.bgcolor("white")

    t = Turtle()
    t.speed(0)

    t.penup()
    t.goto(0, -200)
    t.pendown()
    t.left(90)

    pythagoras_tree(t, order, size)

    print("Click on the window to exit.")
    window.exitonclick()


if __name__ == "__main__":
    try:
        user_input = int(input("Enter recursion level (0-10): "))

        if user_input < 0:
            print("Error: please enter a non-negative integer.")
        else:
            draw_tree(user_input)

    except ValueError:
        print("Error: invalid integer. Please try again.")