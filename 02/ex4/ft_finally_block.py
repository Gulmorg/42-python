class GardenError(Exception):
    def __init__(self, message: str = "Garden Error") -> None:
        self._message: str = message
        super().__init__(self._message)


class PlantError(GardenError):
    def __init__(self, message: str = "Plant Error", input: str = "") -> None:
        self._message: str = message
        self._input: str = input
        super().__init__(self._message)

    def get_intput(self) -> str:
        return self._input


def water_plant(plant_name: str) -> None:
    if plant_name != plant_name.capitalize():
        raise PlantError("Plant name must be capitalized!", plant_name)
    print(f"Watered {plant_name}.")


def test_watering_system() -> None:
    try:
        print("Water system opened.")
        water_plant("Rose")
        water_plant("Nightshade")
        water_plant("tulip")
        water_plant("Poppy")
        water_plant("Wolfsbane")
    except PlantError as e:
        print(f"Caught {e.__class__.__name__}, {e} \
Faulty input: {e.get_intput()}")
        print("Ending tests and returning to main")
        return
    finally:
        print("Water system closed.")


if __name__ == "__main__":
    test_watering_system()
