from ex0 import CreatureFactory, FlameFactory, AquaFactory


def test_factory(factory: CreatureFactory) -> None:
    base = factory.create_base()
    print(base.describe())
    print(base.attack())
    evol = factory.create_evolved()
    print(evol.describe())
    print(evol.attack())


def create_base_fight(f1: CreatureFactory, f2: CreatureFactory) -> None:
    base1 = f1.create_base()
    base2 = f2.create_base()
    print(base1.describe())
    print(" vs.")
    print(base2.describe())
    print(" fight!")
    base1.attack()
    base2.attack()


if __name__ == "__main__":
    flf = FlameFactory()
    aqf = AquaFactory()
    print("Testing Factory")
    test_factory(flf)
    print()
    test_factory(aqf)
    print()
    create_base_fight(flf, aqf)
