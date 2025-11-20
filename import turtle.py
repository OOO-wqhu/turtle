import turtle
import random

class ArtBase:
    def __init__(self, t):
        self.t = t

    def random_color(self):
        r = random.random()
        g = random.random()
        b = random.random()
        self.t.color(r, g, b)


class Art1(ArtBase):
    def draw(self):
        for i in range(50):
            self.random_color()
            self.t.forward(i * 5)
            self.t.right(91)


class Art2(ArtBase):
    def draw(self):
        for _ in range(40):
            self.random_color()
            self.t.circle(random.randint(20, 120))
            self.t.right(10)


class Art3(ArtBase):
    def draw(self):
        for i in range(100):
            self.random_color()
            self.t.forward(i * 3)
            self.t.left(120)


class Art4(ArtBase):
    def draw(self):
        for _ in range(50):
            self.random_color()
            size = random.randint(30, 100)
            for _ in range(4):
                self.t.forward(size)
                self.t.right(90)
            self.t.right(10)


class Art5(ArtBase):
    def draw(self):
        for i in range(80):
            self.random_color()
            self.t.circle(i * 2)
            self.t.left(15)


class Art6(ArtBase):
    def draw(self):
        for i in range(200):
            self.random_color()
            self.t.forward(200 - i)
            self.t.left(123)


class Art7(ArtBase):
    def draw(self):
        for i in range(100):
            self.random_color()
            self.t.pensize(i % 5 + 1)
            self.t.circle(50)
            self.t.right(5)


class Art8(ArtBase):
    def draw(self):
        for i in range(150):
            self.random_color()
            self.t.forward(i * 2)
            self.t.right(89)


class Art9(ArtBase):
    def draw(self):
        for i in range(120):
            self.random_color()
            self.t.circle(100)
            self.t.left(30)


# ---------------------------- main program ----------------------------------

def main():
    screen = turtle.Screen()
    screen.colormode(1.0)
    t = turtle.Turtle()
    t.speed(0)

    print("Which art do you want to generate? Enter number between 1 to 9:")
    choice = int(input("Enter choice: "))

    art_classes = {
        1: Art1, 2: Art2, 3: Art3, 4: Art4, 5: Art5,
        6: Art6, 7: Art7, 8: Art8, 9: Art9
    }

    if choice in art_classes:
        art_obj = art_classes[choice](t)
        art_obj.draw()
    else:
        print("Invalid option")

    turtle.done()


if __name__ == "__main__":
    main()