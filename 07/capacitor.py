from typing import Any
from ex1.factories import (
    HealingCreatureFactory, TransformCreatureFactory
)


def heal(creature: Any, target: str) -> None:
    creature.heal(target)


def transform(creature: Any):
    creature.transform()


def revert(creature: Any):
    creature.revert()


if __name__ == "__main__":
    fac_heal = HealingCreatureFactory()
    bc = fac_heal.create_base()
    print(bc.describe())
    print(bc.attack())
    print(heal(bc, "Basic Target"))
    print()
    ec = fac_heal.create_evolved()
    print(ec.describe())
    print(ec.attack())
    print(heal(ec, "Flying Target"))
    print()

    fac_trans = TransformCreatureFactory()
    bc = fac_trans.create_base()
    print(bc.describe())
    print(bc.attack())
    print(transform(bc))
    print(bc.attack())
    print(revert(bc))
    print()
    ec = fac_trans.create_evolved()
    print(ec.describe())
    print(ec.attack())
    print(transform(ec))
    print(ec.attack())
    print(revert(ec))
