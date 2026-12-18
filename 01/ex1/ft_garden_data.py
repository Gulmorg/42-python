class Plant:
    def __init__(slf, name: str = "", height: int = 0, age: int = 0):
        slf._name: str = name
        slf._height: int = height
        slf._age: int = age

    def show(s):
        print(f"{s._name.capitalize()}: {s._height}cm, {s._age} days old")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    plant = Plant("rose", 25, 30)
    plant.show()
    plant = Plant("quere")
    plant.show()
