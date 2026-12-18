class GardenError(Exception):
    def __init__(self, message: str = "Garden Error"):
        self._message: str = message
        super().__init__(self._message)


class PlantError(GardenError):
    def __init__(self, message: str = "Plant Error"):
        self._message: str = message
        super().__init__(self._message)


class WaterError(GardenError):
    def __init__(self, message: str = "Water Error"):
        self._message: str = message
        super().__init__(self._message)


def progress_garden_ms(ms: int):
    if ms < 0:
        raise GardenError("Can't progress time backwards!")
    print(f"Garden matured for {ms / 1000} seconds!")


def create_plant(name: str):
    if name == "Rose":
        raise PlantError("Roses are forbidden!")
    return f"Created {name}!"


class WaterStorage():
    def __init__(self, reserves: int = 0):
        self._water_reserves: int = reserves

    def water_plants(self, amount: int):
        if amount > self._water_reserves:
            raise WaterError("Not enough water in storage!")

        self._water_reserves -= amount
        print(f"Watered plants using {amount}ml of water, \
{self._water_reserves}ml of water left in storage.")


def test_errors():
    try:
        progress_garden_ms(1000)
        progress_garden_ms(50000)
        progress_garden_ms(-1000)
    except GardenError as e:
        print(e)
    print()

    try:
        print(create_plant("Sunflower"))
        print(create_plant("Rose"))
    except GardenError as e:
        print(e)
    print()

    try:
        storage: WaterStorage = WaterStorage(500)
        storage.water_plants(300)
        storage.water_plants(300)
    except GardenError as e:
        print(e)


if __name__ == "__main__":
    test_errors()
