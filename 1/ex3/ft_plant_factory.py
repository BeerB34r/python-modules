#!/usr/bin/env python3


class Plant:
    def __init__(
        self, plant: str, height: float, age: int, delta: float = 0.1
    ) -> None:
        self._plant = plant
        self._height = height
        self._age = age
        self._delta = delta

    def __str__(self) -> str:
        return f"{self._plant.capitalize()}:\
 {round(self._height, 3)}cm, {self._age} days old"

    def show(self) -> None:
        print(self)

    def grow(self) -> None:
        self._height += self._delta

    def age(self) -> None:
        self._age += 1

    def get_type(self) -> str:
        return self._plant

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age


def main() -> None:
    garden = [
        Plant("Rose", 25, 30),
        Plant("Sunflower", 80, 45),
        Plant("Cactus", 15, 120),
        Plant("Magic beanstalk", 50000, 3, 17500),
        Plant("Hair", 0.1, 300, 0.001),
    ]
    print("=== Plant factory output ===")
    for plant in garden:
        print(plant)


if __name__ == "__main__":
    main()
