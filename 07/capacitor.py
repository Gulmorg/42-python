
from ex1.factories import (
    HealingCreatureFactory, TransformCreatureFactory
)

fac = HealingCreatureFactory()
bc = fac.create_base()
print(bc.describe())
print(bc.attack())
print(bc.heal("Basic Target"))  # type: ignore
print()
ec = fac.create_evolved()
print(ec.describe())
print(ec.attack())
print(ec.heal("Flying Target"))  # type: ignore
print()
fac = TransformCreatureFactory()
bc = fac.create_base()
print(bc.describe())
print(bc.attack())
print(bc.transform())  # type: ignore
print(bc.attack())
print(bc.revert())  # type: ignore
print()
ec = fac.create_evolved()
print(ec.describe())
print(ec.attack())
print(ec.transform())  # type: ignore
print(ec.attack())
print(ec.revert())  # type: ignore
