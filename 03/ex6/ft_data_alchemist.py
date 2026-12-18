import random as rd











def main():
    print("=== Game Data Alchemist ===\n")

    _list_original: list[str] = ['Alice', 'bob', 'Charlie', 'dylan',
                                 'Emma', 'Gregory', 'john', 'kevin', 'Liam']
    print(f"Initial list of players: {_list_original}")

    _list_cap: list[str] = [item.capitalize() for item in _list_original]
    print(f"New list with all names capitalized: {_list_cap}")

    _list_filter: list[str] = [item for item in _list_original
                               if item == item.capitalize()]
    print(f"New list of capitalized names only: {_list_filter}\n")

    _dict_og = {x: round(rd.random() * 1000, 2) for x in _list_cap}
    print(f"Score dict: {_dict_og}")

    _average = sum(_dict_og.values()) / len(_dict_og)
    print(f"Score average is {round(_average, 2)}")

    _dict_hi = {x: _dict_og[x] for x in _dict_og if _dict_og[x] > _average}
    print(f"High scores: {_dict_hi}")
   


if __name__ == "__main__":
    main()