from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self) -> None:
        self._name: str = self.__class__.__name__
        self._creature_type: str

    @abstractmethod
    def attack(self) -> str:
        raise NotImplementedError

    def describe(self) -> str:
        return f"{self._name} is a {self._creature_type} type creature"


class Flameling(Creature):
    def __init__(self) -> None:
        super().__init__()
        self._creature_type = "Fire"

    def attack(self) -> str:
        return f"{self._name} uses Ember!"


class Pyrodon(Creature):
    def __init__(self) -> None:
        super().__init__()
        self._creature_type = "Fire/Flying"

    def attack(self) -> str:
        return f"{self._name} uses Flamethrower!"


class Aquabub(Creature):
    def __init__(self) -> None:
        super().__init__()
        self._creature_type = "Water"

    def attack(self) -> str:
        return f"{self._name} uses Water Gun!"


class Torragon(Creature):
    def __init__(self) -> None:
        super().__init__()
        self._creature_type = "Water"

    def attack(self) -> str:
        return f"{self._name} uses Hydro Pump!"
