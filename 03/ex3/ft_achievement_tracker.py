import random as r


class Player():
    def __init__(self, name: str):
        self._name: str = name

    def assign_achievements(self, ac: set[str]):
        self._ac: set[str] = ac

    def get_name(self) -> str:
        return self._name

    def get_achi(self) -> set[str]:
        return self._ac

    def get_missing(self) -> set[str]:
        _all: set[str] = set(get_all_achi())
        return _all.difference(self._ac)


def get_all_achi() -> tuple:
    _achievements = (
        "First Blood", "Seasoned Slayer", "Untouchable",
        "First Steps", "A New Dawn", "Against All Odds",
        "Cartographer", "Treasure Hunter", "Entrepreneur",
    )
    return _achievements


def get_rand_achi(amount: int) -> set[str]:
    _achievements: tuple = get_all_achi()
    _achievement_count: int = len(_achievements)
    _set: set[str] = set()
    while len(_set) < amount:
        _set.add(_achievements[r.randint(0, _achievement_count - 1)])
    return _set


def gen_player_achievements() -> set:
    return get_rand_achi(r.randint(2, 4))


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    _names = ("Alice", "Bob", "Charlie", "Dylan")
    _players: list[Player] = []
    _distinct: set[str] = set()
    _common: set[str] = set(get_all_achi())
    _unique: list[set[str]] = []

    for i in range(len(_names)):
        _players.append(Player(_names[i]))
        _players[i].assign_achievements(gen_player_achievements())

    for i in range(len(_names)):
        _player_achi = _players[i].get_achi()
        _uq = _player_achi
        _distinct = _distinct.union(_player_achi)
        _common = _common.intersection(_player_achi)
        for j in range(len(_names)):
            if i != j:
                _uq = _uq.difference(_players[j].get_achi())
        _unique.append(_uq)
        print(f"Player {_players[i].get_name()}: {_player_achi}")

    print(f"\nAll distinct achievements: {_distinct}")
    print(f"\nCommon achievements: {_common}\n")
    for i in range(len(_names)):
        print(f"Only {_players[i].get_name()} has: {_unique[i]}")
    print()
    for i in range(len(_names)):
        print(f"{_players[i].get_name()} is missing: \
{_players[i].get_missing()}")
