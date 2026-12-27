from ex0.factories import CreatureFactory
import ex1.creatures as c


class HealingCreatureFactory(CreatureFactory):
    def __init__(self) -> None:
        super().__init__()

    def create_base(self) -> c.Creature:
        return c.Sproutling()

    def create_evolved(self) -> c.Creature:
        return c.Bloomelle()


class TransformCreatureFactory(CreatureFactory):
    def __init__(self) -> None:
        super().__init__()

    def create_base(self) -> c.Creature:
        return c.Shiftling()

    def create_evolved(self) -> c.Creature:
        return c.Morphagon()
