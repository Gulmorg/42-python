from abc import ABC, abstractmethod
import ex0.creatures as c


class CreatureFactory(ABC):
    def __init__(self) -> None:
        super().__init__()

    @abstractmethod
    def create_base(self) -> c.Creature:
        raise NotImplementedError

    @abstractmethod
    def create_evolved(self) -> c.Creature:
        raise NotImplementedError


class FlameFactory(CreatureFactory):
    def __init__(self) -> None:
        super().__init__()

    def create_base(self) -> c.Creature:
        return c.Flameling()

    def create_evolved(self) -> c.Creature:
        return c.Pyrodon()


class AquaFactory(CreatureFactory):
    def __init__(self) -> None:
        super().__init__()

    def create_base(self) -> c.Creature:
        return c.Aquabub()

    def create_evolved(self) -> c.Creature:
        return c.Torragon()
