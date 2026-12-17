def garden_operations(operation_number):
    match operation_number:
        case 0:
            int("asd")
        case 1:
            return 5 / 0
        case 2:
            open("awsdqefqerq3423e13e13e1q3.qwdqedq")
        case 3:
            return "TypeError" + 256
        case _:
            return


def test_error_types():
    for i in range(5):
        try:
            garden_operations(i)
            print("No exceptions were raised.")
        except Exception as e:
            print(f"Caught {e.__class__.__name__}: '{e}'")
        print(f"Succesfully called garden_operations({i})!\n")
    print("Function ended without exceptions.")


if __name__ == "__main__":
    test_error_types()
