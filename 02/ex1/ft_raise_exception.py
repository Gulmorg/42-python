class TempOutOfRangeError(ValueError):
    def __init__(self):
        self.message = "Temperature outside of habitable range!"


def input_temperature(temp_str: str):
    try:
        temp = int(temp_str)
        if temp < 0 or temp > 40:
            raise TempOutOfRangeError

        return temp
    except ValueError as e:
        if e.__class__ == TempOutOfRangeError:
            print(e.message)
        else:
            print(e)
    except TypeError as e:
        print(e)


def test_temperature():
    out = input_temperature("25")
    if (out):
        print(out)
    out = input_temperature("asd")
    if (out):
        print(out)
    out = input_temperature("255")
    if (out):
        print(out)
    out = input_temperature("-167")
    if (out):
        print(out)
    out = input_temperature(TempOutOfRangeError())
    if (out):
        print(out)
    out = input_temperature(25.5)
    if (out):
        print(out)


if __name__ == "__main__":
    test_temperature()
