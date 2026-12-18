class Plant:
    def __init__(self, name: str, height: int, age: int):
        self._name: str = name
        self._height: int = height
        self._age: int = age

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

    def grow(self, growth: int):
        self._height = self._height + growth

    def age(self, days: int):
        self.grow(days * 2)
        self._age = self._age + days

    def show(self):
        print(f"{self._name.capitalize()}: ", end="")
        print(f"{round(self._height, 1)}cm, {self._age} days old")


class Flower(Plant):
    def __init__(self, name: str, height: int, age: int,
                 color: str):
        super().__init__(name, height, age)
        self._color: str = color
        self._bloomed: bool = False

    def bloom(self):
        print(f"[asking the {self._name.lower()} to bloom]")
        self._bloomed = True

    def show(self):
        super().show()
        print(f"Color: {self._color.capitalize()}")
        if self._bloomed:
            print("Rose is blooming beautifully!")
        else:
            print("Rose has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, height: int, age: int,
                 trunk_diameter: int):
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self):
        print(f"[asking the {self._name.lower()} to produce shade]")
        print(f"Tree Oak now produces a shade of \
{self._height}cm long and {self._trunk_diameter}cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height: int, age: int,
                 harvest_season: str, nutritional_value: int):
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def grow(self, growth: int):
        super().grow(growth)

    def age(self, days: int):
        super().age(days)
        print(f"[make {self._name.lower()} grow and age for {days} days]")
        self._nutritional_value += days

    def show(self):
        super().show()
        print(f"Harvest season: {self._harvest_season.capitalize()}")
        print(f"Nutritional value: {self._nutritional_value}")


if __name__ == "__main__":
    p1 = Vegetable("ToMaTo", 5, 15, "ApRiL", 0)
    p1.show()
    p1.age(20)
    p1.show()
