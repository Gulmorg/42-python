class Plant:
    def __init__(slf, name: str = "", height: int = 0, age: int = 0):
        slf.name: str = name
        slf.height: int = height
        slf.age: int = age

    def show(s):
        print(f"{s.name.capitalize()}: {s.height}cm, {s.age} days old")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    plant = Plant("rose", 25, 30)
    plant.show()
    plant = Plant("quere")
    plant.show()
