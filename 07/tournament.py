from ex0.factories import CreatureFactory, AquaFactory, FlameFactory
from ex1.factories import HealingCreatureFactory, TransformCreatureFactory
from ex2.strategies import (
    BattleStrategy, NormalStrategy,
    DefensiveStrategy, AggressiveStrategy
)


def battle(contenders: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    pass


if __name__ == "__main__":
    aqua_fac = AquaFactory()
    flam_fac = FlameFactory()
    heal_fac = HealingCreatureFactory()
    tran_fac = TransformCreatureFactory()

    c_aqua_base = aqua_fac.create_base()
    c_aqua_evol = aqua_fac.create_evolved()
    c_flam_base = flam_fac.create_base()
    c_flam_evol = flam_fac.create_evolved()
    c_heal_base = heal_fac.create_base()
    c_heal_evol = heal_fac.create_evolved()
    c_tran_base = tran_fac.create_base()
    c_tran_evol = tran_fac.create_evolved()

    str_normal = NormalStrategy()
    str_defensive = DefensiveStrategy()
    str_aggressive = AggressiveStrategy()

