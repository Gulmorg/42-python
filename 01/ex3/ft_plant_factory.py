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
    print("=== Plant Factory Output ===")
    plants: list[Plant] = [Plant("Rose", 25, 30),
                           Plant("Oak", 200, 365),
                           Plant("weq", 321, 12),
                           Plant("123", 21, 32),
                           Plant("zxc", 43, 5332)]
    for i in range(5):
        print("Created: ", end="")
        plants[i].show()
