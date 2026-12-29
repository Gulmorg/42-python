def input_temperature(temp_str: str) -> int:
    try:
        return int(temp_str)
    except ValueError:
        print("Error! Value invalid.")
        return -274


def test_temperature(string: str) -> None:
    temp: int = input_temperature(string)
    if (temp >= -273.15):
        print(temp)


if __name__ == "__main__":
    test_temperature("25")
    test_temperature("asd")
    test_temperature("42")
