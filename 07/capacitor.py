
from ex1.factories import (
    HealingCreatureFactory
)
from ex1.capabilities import HealCapability

hf = HealingCreatureFactory()
hc = hf.create_base()
print(hc.describe())
print(hc.attack())
print(hc.heal("Basic Target"))
print()
he = hf.create_evolved()
print(he.describe())
print(he.attack())
print(he.heal("Flying Target"))
