class Plant:
    def __init__(self, name: str = "",
                 height: float = 0, age: int = 0) -> None:
        self._name: str = name
        self._height: float = height
        self._age: int = age

    def get_age(self) -> int:
        return self._age

    def set_age(self, age: int) -> None:
        if (age < 0):
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._age = age
        print(f"Age updated: {self._age}")

    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = height
        print(f"Height updated: {self._height}")

    def grow(self, growth: float = 1) -> None:
        self._height = self._height + growth

    def age(self, days: int = 1) -> None:
        self.grow(days * 0.8)
        self._age = self._age + days

    def show(self) -> None:
        print(f"{self._name.capitalize()}: ", end="")
        print(f"{round(self._height, 1)}cm, {self._age} days old")


if __name__ == "__main__":
    p1: Plant = Plant("Rose", 5, 15)
    p1.set_age(-3)
    p1.set_height(-3)
    p1.show()
    print()
    p1.set_age(3)
    p1.set_height(12)
    p1.show()
