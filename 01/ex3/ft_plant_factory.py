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
    print("=== Plant Factory Output ===")
    plants: list[Plant] = [Plant("Rose", 25, 30),
                           Plant("Oak", 200, 365),
                           Plant("weq", 321, 12),
                           Plant("123", 21, 32),
                           Plant("zxc", 43, 5332)]
    for i in range(5):
        print("Created: ", end="")
        plants[i].show()
