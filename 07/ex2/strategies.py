from abc import ABC, abstractmethod
from typing import Any
from ex0.creatures import Creature


class IncompatibleStrategyError(TypeError):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)


def try_heal(creature: Any) -> bool:
    try:
        creature.heal()
        return True
    except BaseException as e:
        print(f"Caught Exception at try_heal(): {e}")
        return False


def try_transform_revert(creature: Any) -> bool:
    try:
        creature.transform()
        creature.revert()
        return True
    except BaseException as e:
        print(f"Caught Exception at try_transform_revert(): {e}")
        return False


def attack(creature: Any) -> None:
    creature.attack()


def heal(creature: Any, target: str) -> None:
    creature.heal(target)


def transform(creature: Any):
    creature.transform()


def revert(creature: Any):
    creature.revert()


class BattleStrategy(ABC):
    def __init__(self) -> None:
        super().__init__()

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        raise NotImplementedError

    @abstractmethod
    def act(self) -> None:
        raise NotImplementedError


class NormalStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__()

    def is_valid(self, creature: Creature) -> bool:
        if creature:
            return True
        return False

    def act(self):
        try:
            print(attack(self))
        except BaseException:
            raise IncompatibleStrategyError(f"Creature {self} \
is not compatible with {self.__class__.__name__}")


class DefensiveStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__()

    def is_valid(self, creature: Creature) -> bool:
        if try_heal(creature):
            return True
        return False

    def act(self, target: str = "itself") -> None:
        try:
            print(attack(self))
            print(heal(self, target))
        except BaseException:
            raise IncompatibleStrategyError(f"Creature {self} \
is not compatible with {self.__class__.__name__}")


class AggressiveStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__()

    def is_valid(self, creature: Creature) -> bool:
        if try_transform_revert(creature):
            return True
        return False

    def act(self) -> None:
        try:
            print(transform(self))
            print(attack(self))
            print(revert(self))
        except BaseException:
            raise IncompatibleStrategyError(f"Creature {self} \
is not compatible with {self.__class__.__name__}")
