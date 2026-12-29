from ex1.capabilities import HealCapability, TransformCapability
from ex0.creatures import Creature


class Sproutling(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__()
        self._creature_type = "Nature/Support"

    def attack(self) -> str:
        return f"{self._name} uses Razor Leaves!"

    def heal(self, target: str = "itself"):
        return f"{self._name} healed {target}."


class Bloomelle(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__()
        self._creature_type = "Nature/Support"

    def attack(self) -> str:
        return f"{self._name} uses Thorns!"

    def heal(self, target: str = "itself"):
        return f"{self._name} healed {target}. It's super effective!"


class Shiftling(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__()
        self._creature_type = "Void/Transform"

    def attack(self) -> str:
        if self._transformed:
            return f"{self._name} uses Amazingly Transfromed Void Bolt!"
        return f"{self._name} uses Void Bolt!"

    def transform(self) -> str:
        if self._transformed:
            return f"{self._name} was already transformed."
        self._transformed = True
        return f"{self._name} has transformed!"

    def revert(self) -> str:
        if not self._transformed:
            return f"{self._name} had no transformations to revert."
        self._transformed = False
        return f"{self._name} has reverted."


class Morphagon(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__()
        self._creature_type = "Void/Transform"

    def attack(self) -> str:
        if self._transformed:
            return f"{self._name} uses Amazingly Transfromed Void Comet!"
        return f"{self._name} uses Void Comet!"

    def transform(self) -> str:
        if self._transformed:
            return f"{self._name} was already transformed."
        self._transformed = True
        return f"{self._name} has transformed!"

    def revert(self) -> str:
        if not self._transformed:
            return f"{self._name} had no transformations to revert."
        self._transformed = False
        return f"{self._name} has reverted."
