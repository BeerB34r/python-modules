#!/usr/bin/env python3


class Plant:
    def __init__(self, plant: str, height: int, age: int) -> None:
        self._plant = plant
        self._height = height
        self._age = age

    def __str__(self) -> str:
        return (
            f"{self._plant.capitalize()}: {self._height}cm, "
            f"{self._age} days old"
        )

    def __repr__(self) -> str:
        return str(self)

    def show(self) -> None:
        print(self)


def main() -> None:
    garden = [
        Plant("Rose", 25, 30),
        Plant("Sunflower", 80, 45),
        Plant("Cactus", 15, 120),
    ]
    for plant in garden:
        print(plant)
    print(garden)


if __name__ == "__main__":
    main()
