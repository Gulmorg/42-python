import math


def get_player_pos() -> tuple[float, float, float]:
    while 1:
        lst: list[str] = input("\
Enter new coordinates as floats in format 'x,y,z': ").split(',')
        if len(lst) != 3:
            print("Invalid syntax")
            continue
        i: int = 0
        try:
            for i in range(len(lst)):
                float(lst[i])
            _output: tuple[float, float, float] = (
                float(lst[0]), float(lst[1]), float(lst[2])
            )
            break
        except ValueError as e:
            print(f"Error on parameter '{lst[i]}' {e}")
    return _output


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    coords = get_player_pos()
    print(f"Got a first tuple: {coords}")
    print(f"It includes: X={coords[0]}, Y={coords[1]}, Z={coords[2]}")
    dist = math.sqrt((coords[0])**2 + (coords[1])**2 + (coords[2])**2)
    print(f"Distance to center: {round(dist, 4)}")
    print("\nGet a second set of coordinates")
    new_coords = get_player_pos()
    dist = math.sqrt(
        (new_coords[0] - coords[0])**2 +
        (new_coords[1] - coords[1])**2 +
        (new_coords[2] - coords[2])**2
    )
    print(f"Distance between the 2 sets of coordinates: {round(dist, 4)}")
