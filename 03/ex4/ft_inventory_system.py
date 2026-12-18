import sys as s


def create_inventory(argc: int, argv: list[str]) -> dict[str, int]:
    _dict: dict[str, int] = dict()
    for i in range(argc):
        try:
            _kv: list[str] = argv[i].split(':')
            if _dict.keys().__contains__(_kv[0]):
                print(f"Redundant item '{_kv[0]}' - discarding")
                continue
            if len(_kv) != 2:
                print(f"Error - invalid parameter '{argv[i]}'")
                continue
            _dict.update({_kv[0]: int(_kv[1])})
        except ValueError as e:
            print(f"Quantity error for '{_kv[0]}': {e}")
        except Exception as e:
            print(f"Unexpected exception: {e}")
    print(f"Got inventory: {_dict}")
    return _dict


def main(argc: int, argv: list[str]):
    _dict: dict[str, int] = create_inventory(argc, argv)
    _keys: list[str] = list(_dict.keys())
    _values: list[int] = list(_dict.values())
    _count = len(_dict)
    _total: int = 0
    _max_key: str = ""
    _max_value: int = 0
    _min_key: str = _keys[0]
    _min_value: int = _values[0]

    print("Item list: [", end="")
    for i in range(len(_dict)):
        _total += _values[i]
        if i < len(_dict) - 1:
            print(f"'{_keys[i]}'", end=", ")
        else:
            print(f"'{_keys[i]}'", end="]\n")

    print(f"Total quantity of the {_count} items: {_total}")
    for key in _dict:
        _percent: float = round((_dict[key] * 100) / _total, 1)
        print(f"Item {key} represents {_percent}%")
    for i in range(len(_values)):
        if _values[i] > _max_value:
            _max_value = _values[i]
            _max_key = _keys[i]
        if _values[i] < _min_value:
            _min_value = _values[i]
            _min_key = _keys[i]
    print(f"Item most abundant: {_max_key} with quantity {_dict[_max_key]}")
    print(f"Item least abundant: {_min_key} with quantity {_dict[_min_key]}")
    _dict.update({"magic_item": 3})
    print(f"Updated inventory: {_dict}")


if __name__ == "__main__":
    argc: int = len(s.argv)
    if argc > 1:
        s.argv.remove(s.argv[0])
        main(argc - 1, s.argv)
