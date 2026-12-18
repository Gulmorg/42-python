class Plant:
    def __init__(self, name: str = "", height: int = 0, age: int = 0):
        self._name: str = name
        self._height: int = height
        self._age: int = age

    def show(self):
        print(f"{self._name.capitalize()}: \
{round(self._height, 1)}cm, {self._age} days old")

    def grow(self, growth: int = 1):
        self._height = self._height + growth

    def age(self, days: int = 1):
        self.grow(days * 2)
        self._age = self._age + days


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    plant: Plant = Plant("rose", 25, 30)
    plant.show()
    start_height: int = plant._height
    for i in range(7):
        print(f"=== Day {i + 1} ===")
        plant.age(1)
        plant.show()
    print(f"Growth this week: {round(plant._height - start_height, 2)}")
