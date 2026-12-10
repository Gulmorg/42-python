class Plant:
    def __init__(self, name: str = "", height: int = 0, age: int = 0):
        self._name = name
        self._height = height
        self._age = age

    def get_age(self):
        return self._age

    def set_age(self, age):
        if (age < 0):
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._age = age

    def get_height(self):
        return self._height

    def set_height(self, age):
        if (age < 0):
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._age = age

    def grow(self, growth: int = 1):
        self._height = self._height + growth

    def age(self, days: int = 1):
        self.grow(days * 0.8)
        self._age = self._age + days

    def show(self):
        print(f"{self._name.capitalize()}: ", end="")
        print(f"{round(self._height, 1)}cm, {self._age} days old")


class Flower(Plant):
    def __init__(self, name: str = "", height:
                 int = 0, age: int = 0, color: str = ""):
        Plant.__init__(self, name, height, age)
        self._color = color


if __name__ == "__main__":
    p1 = Flower("Rose", 5, 15, "White")
    p1.set_age(-3)
    p1.show()
    p1.set_height(-3)
    p1.show()
