#!/usr/bin/env python3


class GardenError(Exception):
    def __str__(self) -> str:
        if len(self.args):
            return super().__str__()
        else:
            return "GardenError"

    pass


class PlantError(GardenError):
    def __str__(self) -> str:
        if len(self.args):
            return super().__str__()
        else:
            return "PlantError"


class WaterError(GardenError):
    def __str__(self) -> str:
        if len(self.args):
            return super().__str__()
        else:
            return "WaterError"


def water_plant(plant_name: str) -> None:
    if plant_name.capitalize() != plant_name:
        raise PlantError(f"plant name is not capitalized: {plant_name}")
    print(f"{plant_name} binted")


def test_watering_system(plants: list[str]) -> None:
    print("opening water system")
    try:
        for plant in plants:
            water_plant(plant)
            print(f"{plant}: [OK]")
    except PlantError as e:
        print(f"EEEEEEEEEEYIKES: {e}")
    finally:
        print("closing watering system :3")


def main() -> None:
    print("valid plants")
    test_watering_system(["Bogos", "Jeff", "Johnny"])
    print("invalid plants")
    test_watering_system(["Bogos", "Jeff", "cumjar"])
    print("exiting")


if __name__ == "__main__":
    main()
