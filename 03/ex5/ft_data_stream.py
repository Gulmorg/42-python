import random as rd


def consume_event(list: list[tuple[str, str]]):
    while len(list):
        _index = rd.randint(0, len(list) - 1)
        _ret = list[_index]
        list.remove(list[_index])
        yield _ret


def gen_event():
    _names = ("bob", "charlie", "dylan", "alice", "1", "2", "3", "4", "5", "6")
    _actions = ("run", "eat", "sleep", "grab",
                "move", "climb", "swim", "release", "w", "q", "e", "r")
    while 1:
        yield tuple((_names[rd.randint(0, len(_names) - 1)],
                    _actions[rd.randint(0, len(_actions) - 1)]))


def main():
    _gen = gen_event()
    for i in range(1000):
        _event = next(_gen)
        print(f"{_event[0]} did action {_event[1]}")

    _list: list[tuple[str, str]] = []
    for i in range(10):
        _list.append(next(_gen))

    print(f"Built list of 10 events: {_list}")

    _con = consume_event(_list)
    for i in range(10):
        print(f"\nGot event from list: {next(_con)}")
        print(f"Remains in list: {_list}")


if __name__ == "__main__":
    main()
