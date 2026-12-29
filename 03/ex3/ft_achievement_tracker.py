import random as r


class Player():
    def __init__(self, name: str) -> None:
        self._name: str = name

    def assign_achievements(self, ac: set[str]) -> None:
        self._ac: set[str] = ac

    def get_name(self) -> str:
        return self._name

    def get_achi(self) -> set[str]:
        return self._ac

    def get_missing(self) -> set[str]:
        _all: set[str] = set(get_all_achi())
        return _all.difference(self._ac)


def get_all_achi() -> tuple[str, ...]:
    achs: tuple[str, ...] = (
        "First Blood", "Seasoned Slayer", "Untouchable",
        "First Steps", "A New Dawn", "Against All Odds",
        "Cartographer", "Treasure Hunter", "Entrepreneur",
    )
    return achs


def get_rand_achi(amount: int) -> set[str]:
    achs: tuple[str, ...] = get_all_achi()
    ach_count: int = len(achs)
    output: set[str] = set()
    while len(output) < amount:
        output.add(achs[r.randint(0, ach_count - 1)])
    return output


def gen_player_achievements() -> set[str]:
    return get_rand_achi(r.randint(2, 4))


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    names = ("Alice", "Bob", "Charlie", "Dylan")
    players: list[Player] = []
    distinct: set[str] = set()
    common: set[str] = set(get_all_achi())
    unique: list[set[str]] = []

    for i in range(len(names)):
        players.append(Player(names[i]))
        players[i].assign_achievements(gen_player_achievements())

    for i in range(len(names)):
        player_achis = players[i].get_achi()
        uq = player_achis
        distinct = distinct.union(player_achis)
        common = common.intersection(player_achis)
        for j in range(len(names)):
            if i != j:
                uq = uq.difference(players[j].get_achi())
        unique.append(uq)
        print(f"Player {players[i].get_name()}: {player_achis}")

    print(f"\nAll distinct achievements: {distinct}")
    print(f"\nCommon achievements: {common}\n")
    for i in range(len(names)):
        print(f"Only {players[i].get_name()} has: {unique[i]}")
    print()
    for i in range(len(names)):
        print(f"{players[i].get_name()} is missing: \
{players[i].get_missing()}")
