class TempOutOfRangeError(ValueError):
    def __init__(self, message: str) -> None:
        self._message = message

    def get_message(self) -> str:
        return self._message


def input_temperature(temp_str: str) -> int:
    try:
        temp = int(temp_str)
        if temp < 0:
            raise TempOutOfRangeError(f"input_temperature error: {temp}°C \
is too hot for plants (max 40°C)")
        elif temp > 40:
            raise TempOutOfRangeError(f"input_temperature error: {temp}°C \
is too cold for plants (min 0°C)")
        return temp
    except TempOutOfRangeError as e:
        print(f"Caught: {e.get_message()}")
        return -274
    except BaseException as e:
        print(f"Caught: {e}")
        return -274


def test_temperature():
    out = input_temperature("25")
    if (out >= -273.15):
        print(out)
    out = input_temperature("asd")
    if (out >= -273.15):
        print(out)
    out = input_temperature("255")
    if (out >= -273.15):
        print(out)
    out = input_temperature("-167")
    if (out >= -273.15):
        print(out)
    out = input_temperature(TempOutOfRangeError(""))  # type: ignore
    if (out >= -273.15):
        print(out)
    out = input_temperature("42")
    if (out >= -273.15):
        print(out)


if __name__ == "__main__":
    test_temperature()
    print("Program finished without crashing.")
