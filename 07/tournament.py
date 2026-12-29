from ex0.creatures import Creature
from ex0.factories import CreatureFactory, AquaFactory, FlameFactory
from ex1.factories import HealingCreatureFactory, TransformCreatureFactory
from ex2.strategies import (
    BattleStrategy,
    NormalStrategy, DefensiveStrategy, AggressiveStrategy
)


def battle(contenders: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    creat_a_valid: bool = True
    print("*** Tournament ***")
    print(f"{len(contenders)} opponents involved")
    for i in range(len(contenders)):
        creat_a: Creature = contenders[i][0].create_base()
        strat_a: BattleStrategy = contenders[i][1]
        j: int = i + 1
        while j < (len(contenders)):
            if creat_a_valid:
                try:
                    creat_b: Creature = contenders[j][0].create_base()
                    strat_b: BattleStrategy = contenders[j][1]
                    print("\n* Battle *")
                    print(creat_a.describe())
                    print(" vs.")
                    print(creat_b.describe())
                    print(" fight!")
                    if not strat_a.is_valid(creat_a):
                        print(f"Battle error, aborting tournament: \
Invalid Creature '{creat_a.__class__.__name__}' \
for {strat_a.__class__.__name__}")
                        creat_a_valid = False
                        continue
                    if not strat_b.is_valid(creat_b):
                        print(f"Battle error, aborting tournament: \
  Invalid Creature '{creat_b.__class__.__name__}' \
for {strat_b.__class__.__name__}")
                        continue
                    else:
                        strat_a.act(creat_a)
                        strat_b.act(creat_b)
                except BaseException as e:
                    print(f"Caught Exception in battle({i}, {j}): {e}")
                finally:
                    j += 1


if __name__ == "__main__":
    aqua_fac = AquaFactory()
    flam_fac = FlameFactory()
    heal_fac = HealingCreatureFactory()
    tran_fac = TransformCreatureFactory()

    normal = NormalStrategy()
    defensive = DefensiveStrategy()
    aggressive = AggressiveStrategy()

    contenders: list[tuple[CreatureFactory, BattleStrategy]] = [
        (aqua_fac, normal),
        (heal_fac, defensive),
        (tran_fac, aggressive)
    ]
    battle(contenders)
