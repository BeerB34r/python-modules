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


def exception_raiser(exception_id: int) -> None:
    match exception_id:
        case 0:
            raise GardenError
        case 1:
            raise GardenError("i put an argument in this time")
        case 2:
            raise PlantError
        case 3:
            raise PlantError("i put an argument in this time")
        case 4:
            raise WaterError
        case 5:
            raise WaterError("i put an argument in this time")


def test_custom_exceptions() -> None:
    def test(case: int) -> str:
        try:
            return f"{case} -> {exception_raiser(case)}"
        except GardenError as e:
            return f'"{case}" -> {e}'

    print("starting tests...")
    for i in range(0, 7):
        print(test(i))
    print("tests complete!")


if __name__ == "__main__":
    test_custom_exceptions()
