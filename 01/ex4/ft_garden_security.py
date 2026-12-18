class Plant:
    def __init__(self, name: str = "", height: int = 0, age: int = 0):
        self._name: str = name
        self._height: int = height
        self._age: int = age

    def get_age(self) -> int:
        return self._age

    def set_age(self, age):
        if (age < 0):
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._age = age

    def get_height(self) -> int:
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
        self.grow(days * 2)
        self._age = self._age + days

    def show(self):
        print(f"{self._name.capitalize()}: ", end="")
        print(f"{round(self._height, 1)}cm, {self._age} days old")


if __name__ == "__main__":
    p1: Plant = Plant("Rose", 5, 15)
    p1.set_age(-3)
    p1.show()
    p1.set_height(-3)
    p1.show()
