def garden_operations(operation_number: int) -> int:
    match operation_number:
        case 0:
            return int("asd")
        case 1:
            return int(5 / 0)  # type: ignore
        case 2:
            open("awsdqefqerq3423e13e13e1q3.qwdqedq")
            return 1
        case 3:
            return "TypeError" + 256  # type: ignore
        case _:
            return 0


def test_error_types() -> None:
    for i in range(5):
        try:
            garden_operations(i)
            print("No exceptions were raised.")
        except Exception as e:
            print(f"Caught {e.__class__.__name__}: '{e}'")
        print(f"Succesfully called garden_operations({i})!\n")
    print("Function ended without crashing.")


if __name__ == "__main__":
    test_error_types()
