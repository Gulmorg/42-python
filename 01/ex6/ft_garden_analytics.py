class Plant:
    def __init__(self, name: str, height: int, age: int):
        self._name: str = name
        self._height: int = height
        self._age: int = age
        self._data: Plant.PlantData = self.PlantData()

    class PlantData:
        def __init__(self):
            self._grow_calls: int = 0
            self._age_calls: int = 0
            self._show_calls: int = 0

        def inrease_grow_calls(self):
            self._grow_calls += 1

        def inrease_age_calls(self):
            self._age_calls += 1

        def inrease_show_calls(self):
            self._show_calls += 1

        def show(self):
            print(f"Stats: \
{self._grow_calls} grow, {self._age_calls} age, {self._show_calls} show")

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

    @staticmethod
    def is_adult(age: int):
        if (age >= 365):
            return True
        else:
            return False

    @classmethod
    def create_anonymous(self):
        return Plant("Unkonwn Plant", 0, 0)

    def grow(self, growth: int):
        self._height = self._height + growth
        self._data.inrease_grow_calls()

    def age(self, days: int):
        self.grow(days * 2)
        self._age = self._age + days
        self._data.inrease_age_calls()

    def show(self):
        print(f"{self._name.capitalize()}: ", end="")
        print(f"{round(self._height, 1)}cm, {self._age} days old")
        self._data.inrease_show_calls()

    def show_data(self):
        self._data.show()


class Flower(Plant):
    def __init__(self, name: str, height: int, age: int,
                 color: str):
        super().__init__(name, height, age)
        self._color: str = color
        self._bloomed: bool = False

    def bloom(self):
        print(f"[asking the {self._name.lower()} to bloom]")
        self._bloomed = True
        self._seed: Seed = Seed()
        self._seed.add_seed(42)

    def show(self):
        super().show()
        print(f"Color: {self._color.capitalize()}")
        if self._bloomed:
            print("Rose is blooming beautifully!")
            print(f"Seeds: {self._seed.get_seed_count()}")
        else:
            print("Rose has not bloomed yet")


class Seed(Flower):
    def __init__(self):
        self._seed_count: int = 0

    def add_seed(self, amount: int):
        self._seed_count += amount

    def get_seed_count(self):
        return self._seed_count


class Tree(Plant):
    def __init__(self, name: str, height: int, age: int,
                 trunk_diameter: int):
        super().__init__(name, height, age)
        self._trunk_diameter: int = trunk_diameter
        self._data: Tree.TreeData = self.TreeData()

    class TreeData(Plant.PlantData):
        def __init__(self):
            super().__init__()
            self._shade_calls: int = 0

        def inrease_shade_calls(self):
            self._shade_calls += 1

        def show(self):
            super().show()
            print(self._shade_calls, "shade")

    def produce_shade(self):
        print(f"[asking the {self._name.lower()} to produce shade]")
        print(f"Tree Oak now produces a shade of \
{self._height}cm long and {self._trunk_diameter}cm wide.")
        self._data.inrease_shade_calls()

    def show(self):
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter}cm")

    def show_data(self):
        self._data.show()


class Vegetable(Plant):
    def __init__(self, name: str, height: int, age: int,
                 harvest_season: str, nutritional_value: int):
        super().__init__(name, height, age)
        self._harvest_season: str = harvest_season
        self._nutritional_value: int = nutritional_value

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
    # plant = Flower("Dandelion", 15, 250, "Yellow")
    # plant.show()
    # plant.show_data()
    # print()
    # plant.grow(1)
    # plant.age(15)
    # plant.show()
    # plant.show_data()
    # print()
    # plant.bloom()
    # plant.show()
    # plant.show_data()

    tree = Tree("Oak", 20, 230, 250)
    tree.show()
    tree.show_data()
    print()
    tree.grow(1)
    tree.age(15)
    tree.show()
    tree.show_data()
    print()
    tree.produce_shade()
    tree.show()
    tree.show_data()
