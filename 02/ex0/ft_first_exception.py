def input_temperature(temp_str: str):
    try:
        return int(temp_str)
    except ValueError:
        print("Error! Value invalid.")


def test_temperature(string: str):
    out = input_temperature(string)
    if (out):
        print(out)


if __name__ == "__main__":
    test_temperature("25")
    test_temperature("asd")
