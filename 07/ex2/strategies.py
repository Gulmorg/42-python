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
    except BaseException:
        return False


def try_transform_revert(creature: Any) -> bool:
    try:
        creature.transform()
        creature.revert()
        return True
    except BaseException:
        return False


def attack(creature: Any) -> str:
    return creature.attack()


def heal(creature: Any, target: str) -> str:
    return creature.heal(target)


def transform(creature: Any) -> str:
    return creature.transform()


def revert(creature: Any) -> str:
    return creature.revert()


class BattleStrategy(ABC):
    def __init__(self) -> None:
        super().__init__()

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        raise NotImplementedError

    @abstractmethod
    def act(self, creature: Creature) -> None:
        raise NotImplementedError


class NormalStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__()

    def is_valid(self, creature: Creature) -> bool:
        if creature:
            return True
        return False

    def act(self, creature: Creature):
        try:
            print(attack(creature))
        except BaseException:
            raise IncompatibleStrategyError(f"Creature {creature} \
is not compatible with {self.__class__.__name__}")


class DefensiveStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__()

    def is_valid(self, creature: Creature) -> bool:
        if try_heal(creature):
            return True
        return False

    def act(self, creature: Creature, target: str = "itself") -> None:
        try:
            print(attack(creature))
            print(heal(creature, target))
        except BaseException:
            raise IncompatibleStrategyError(f"Creature {creature} \
is not compatible with {self.__class__.__name__}")


class AggressiveStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__()

    def is_valid(self, creature: Creature) -> bool:
        if try_transform_revert(creature):
            return True
        return False

    def act(self, creature: Creature) -> None:
        try:
            print(transform(creature))
            print(attack(creature))
            print(revert(creature))
        except BaseException:
            raise IncompatibleStrategyError(f"Creature {creature} \
is not compatible with {self.__class__.__name__}")
