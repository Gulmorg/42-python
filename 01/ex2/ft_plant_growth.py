class Plant:
    def __init__(self, name: str = "", height: int = 0, age: int = 0):
        self.plant_name: str = name
        self.plant_height: int = height
        self.plant_age: int = age

    def show(self):
        print(f"{self.plant_name.capitalize()}: \
{round(self.plant_height, 1)}cm, {self.plant_age} days old")

    def grow(self, growth: int = 1):
        self.plant_height = self.plant_height + growth

    def age(self, days: int = 1):
        self.grow(days * 2)
        self.plant_age = self.plant_age + days


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    plant: Plant = Plant("rose", 25, 30)
    plant.show()
    start_height: int = plant.plant_height
    for i in range(7):
        print(f"=== Day {i + 1} ===")
        plant.age(1)
        plant.show()
    print(f"Growth this week: {round(plant.plant_height - start_height, 2)}")
