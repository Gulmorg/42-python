import random as rd


def main() -> None:
    print("=== Game Data Alchemist ===\n")

    lst_og: list[str] = ['Alice', 'bob', 'Charlie', 'dylan',
                         'Emma', 'Gregory', 'john', 'kevin', 'Liam']
    print(f"Initial list of players: {lst_og}")

    lst_cap: list[str] = [item.capitalize() for item in lst_og]
    print(f"New list with all names capitalized: {lst_cap}")

    lst_filter: list[str] = [item for item in lst_og
                             if item == item.capitalize()]
    print(f"New list of capitalized names only: {lst_filter}\n")

    dct_og: dict[str, float] = {x: round(rd.random() * 1000, 2)
                                for x in lst_cap}
    print(f"Score dict: {dct_og}")

    average: float = sum(dct_og.values()) / len(dct_og)
    print(f"Score average is {round(average, 2)}")

    dct_high: dict[str, float] = {key: dct_og[key] for key in dct_og.keys()
                                  if dct_og[key] > average}
    print(f"High scores: {dct_high}")


if __name__ == "__main__":
    main()
