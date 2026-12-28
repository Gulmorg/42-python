def ft_count_harvest_iterative() -> None:
    rng: int = int(input("Days until harvest: "))
    for i in range(rng):
        print("Day", i + 1)
    print("Harvest time!")
