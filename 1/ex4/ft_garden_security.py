#!/usr/bin/env python3


from sys import stderr


class Plant:
    def __init__(
        self, plant: str, height: float, age: int, delta: float = 0.1
    ) -> None:
        self._plant = plant
        if self.set_height(height):
            raise ValueError(f"Negative height disallowed ({height})")
        if self.set_age(age):
            raise ValueError(f"Negative age disallowed ({age})")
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

    def set_age(self, age: int) -> bool:
        if age < 0:
            print(
                f"{self._plant.capitalize()}: Error, age cannot be negative",
                file=stderr,
            )
            return True
        else:
            self._age = age
            return False

    def set_height(self, height: float) -> bool:
        if height < 0:
            print(
                f"{self._plant.capitalize()}: "
                "Error, height cannot be negative",
                file=stderr,
            )
            return True
        else:
            self._height = height
            return False


def main() -> None:
    def try_update_height(plant: Plant, height: float) -> None:
        if plant.set_height(height):
            print("Height update rejected")
        else:
            print(f"Height updated: {plant.get_height()}")

    def try_update_age(plant: Plant, age: int) -> None:
        if plant.set_age(age):
            print("Height update rejected")
        else:
            print(f"Height updated: {plant.get_age()}")

    print("=== Garden Security System ===")
    rose = Plant("Rose", 15, 10)
    print(f"Plant created: {rose}")
    try_update_height(rose, 25)
    try_update_age(rose, 30)
    try_update_height(rose, -1)
    try_update_age(rose, -1)
    print(f"Current state: {rose}")


if __name__ == "__main__":
    main()
