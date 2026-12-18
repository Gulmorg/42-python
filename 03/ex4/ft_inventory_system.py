import sys as s


def parse_input(argc: int, argv: list[str]) -> dict[str, int]:
    _dict: dict[str, int] = dict()
    for i in range(argc):
        try:
            _kv: list[str] = argv[i].split(':')
            _dict.update(tuple(_kv[0], int(_kv[1])))
        except Exception as e:
            print(f"Class: '{e.__class__.__name__}', Body: {e}")
    return _dict


def main(argc: int, argv: list[str]):
    _dict: dict[str, int] = parse_input(argc, argv)
    print(_dict)


if __name__ == "__main__":
    argc: int = len(s.argv)
    if argc > 1:
        s.argv.remove(s.argv[0])
        main(argc - 1, s.argv)
