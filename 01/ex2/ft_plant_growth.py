class Plant:
    def __init__(self, name: str = "",
                 height: float = 0, age: int = 0) -> None:
        self._name: str = name
        self._height: float = height
        self._age: int = age

    def get_height(self) -> float:
        return self._height

    def show(self) -> None:
        print(f"{self._name.capitalize()}: \
{round(self._height, 1)}cm, {self._age} days old")

    def grow(self, growth: float = 1) -> None:
        self._height = self._height + growth

    def age(self, days: int = 1) -> None:
        self.grow(days * 0.8)
        self._age = self._age + days


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    plant: Plant = Plant("rose", 25, 30)
    plant.show()
    start_height: float = plant.get_height()
    for i in range(7):
        print(f"=== Day {i + 1} ===")
        plant.age(1)
        plant.show()
    print(f"Growth this week: {round(plant.get_height() - start_height, 2)}cm")
