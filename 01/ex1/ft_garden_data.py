class Plant:
    def __init__(self, name: str = "", height: int = 0, age: int = 0) -> None:
        self._name: str = name
        self._height: int = height
        self._age: int = age

    def show(self):
        print(f"{self._name.capitalize()}: \
{self._height}cm, {self._age} days old")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    plant = Plant("rose", 25, 30)
    plant.show()
    plant = Plant("sunflower", 12, 45)
    plant.show()
    plant = Plant("cactus", 22, 43)
    plant.show()
