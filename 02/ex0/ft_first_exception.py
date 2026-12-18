def input_temperature(temp_str: str) -> int:
    try:
        return int(temp_str)
    except ValueError:
        print("Error! Value invalid.")
        return 0


def test_temperature(string: str):
    out: int = input_temperature(string)
    if (out):
        print(out)


if __name__ == "__main__":
    test_temperature("25")
    test_temperature("asd")
