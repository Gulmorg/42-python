
from ex1.factories import (
    HealingCreatureFactory
)

hf = HealingCreatureFactory()
hc = hf.create_base()
print(hc.describe())
print(hc.attack())
print(hc.heal("Basic Target"))  # type: ignore
print()
he = hf.create_evolved()
print(he.describe())
print(he.attack())
print(he.heal("Flying Target"))  # type: ignore
