import sys as s


def create_inventory(argc: int, argv: list[str]) -> dict[str, int]:
    dct: dict[str, int] = dict()
    for i in range(argc):
        kv: list[str] = []
        try:
            kv = argv[i].split(':')
            if dct.keys().__contains__(kv[0]):
                print(f"Redundant item '{kv[0]}' - discarding")
                continue
            if len(kv) != 2:
                print(f"Error - invalid parameter '{argv[i]}'")
                continue
            dct.update({kv[0]: int(kv[1])})
        except ValueError as e:
            print(f"Quantity error for '{kv[0]}': {e}")
        except Exception as e:
            print(f"Unexpected exception: {e}")
    print(f"Got inventory: {dct}")
    return dct


def main(argc: int, argv: list[str]) -> None:
    dct: dict[str, int] = create_inventory(argc, argv)
    keys: list[str] = list(dct.keys())
    values: list[int] = list(dct.values())
    dct_len = len(dct)
    total: int = 0
    max_key: str = ""
    max_value: int = 0
    min_key: str = keys[0]
    min_value: int = values[0]

    print("Item list: [", end="")
    for i in range(len(dct)):
        total += values[i]
        if i < len(dct) - 1:
            print(f"'{keys[i]}'", end=", ")
        else:
            print(f"'{keys[i]}'", end="]\n")

    print(f"Total quantity of the {dct_len} items: {total}")
    for key in dct.keys():
        percent: float = round((dct[key] * 100) / total, 1)
        print(f"Item {key} represents {percent}%")
    for i in range(len(values)):
        if values[i] > max_value:
            max_value = values[i]
            max_key = keys[i]
        if values[i] < min_value:
            min_value = values[i]
            min_key = keys[i]
    print(f"Item most abundant: {max_key} with quantity {dct[max_key]}")
    print(f"Item least abundant: {min_key} with quantity {dct[min_key]}")
    dct.update({"magic_item": 3})
    print(f"Updated inventory: {dct}")


if __name__ == "__main__":
    argc: int = len(s.argv)
    if argc > 1:
        s.argv.remove(s.argv[0])
        main(argc - 1, s.argv)
