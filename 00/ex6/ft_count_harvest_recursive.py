def print_days(i: int) -> None:
    if i:
        print_days(i - 1)
    print("Day", i + 1)


def ft_count_harvest_recursive() -> None:
    rng: int = int(input("Days until harvest: "))
    print_days(rng - 1)
    print("Harvest time!")
