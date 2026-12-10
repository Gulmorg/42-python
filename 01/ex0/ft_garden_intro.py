def display_plant_info(name: str, height: int, age: int):
    print(f"=== Welcome to My Garden ===\n\
Plant: {name.capitalize()}\n\
Height: {height}cm\n\
Age: {age} days\n\n\
=== End of Program ===")


if __name__ == "__main__":
    display_plant_info("rose", 25, 30)
