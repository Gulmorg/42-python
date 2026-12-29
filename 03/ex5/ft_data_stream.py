import random as rd
from typing import Generator


def consume_event(list: list[tuple[str, str]]) -> Generator[tuple[str, str]]:
    while len(list):
        _index: int = rd.randint(0, len(list) - 1)
        _ret: tuple[str, str] = list[_index]
        list.remove(list[_index])
        yield _ret


def gen_event() -> Generator[tuple[str, str]]:
    names: tuple[str, ...] = (
        "bob", "charlie", "dylan", "alice",
        "1", "2", "3", "4", "5", "6"
    )
    actns: tuple[str, ...] = (
        "run", "eat", "sleep", "grab",
        "move", "climb", "swim", "release",
        "w", "q", "e", "r"
    )
    while 1:
        yield (
            names[rd.randint(0, len(names) - 1)],
            actns[rd.randint(0, len(actns) - 1)]
        )


def main() -> None:
    gen: Generator[tuple[str, str]] = gen_event()
    for _ in range(1000):
        event = next(gen)
        print(f"{event[0]} did action {event[1]}")

    lst: list[tuple[str, str]] = []
    for _ in range(10):
        lst.append(next(gen))

    print(f"Built list of 10 events: {lst}")

    gen = consume_event(lst)
    for _ in range(10):
        print(f"\nGot event from list: {next(gen)}")
        print(f"Remains in list: {lst}")


if __name__ == "__main__":
    main()
