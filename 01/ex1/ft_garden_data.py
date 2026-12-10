class Plant:
    def __init__(self, name: str = "", height: int = 0, age: int = 0):
        self.name = name
        self.height = height
        self.age = age


if __name__ == "__main__":
    plant = Plant("Rose", 25, 30)
    print(plant.name)
    print(plant.height)
    print(plant.age)
    plant = Plant()
    print(plant.name)
    print(plant.height)
    print(plant.age)

