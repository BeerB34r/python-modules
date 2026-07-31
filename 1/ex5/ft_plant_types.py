#!/usr/bin/env python3
from enum import Enum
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
        return (
            f"{self._plant.capitalize()}: "
            f"{round(self._height, 3)}cm, {self._age} days old"
        )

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


class Flower(Plant):
    def __init__(
        self,
        type: str,
        height: float,
        age: int,
        color: str,
        in_bloom: bool,
        delta: float = 0.1,
    ) -> None:
        super().__init__(type, height, age, delta)
        self._color = color
        self._in_bloom = in_bloom

    def __str__(self) -> str:
        return (
            f"{super().__str__()}, "
            f"{self._color.capitalize()} color, "
            f"{'in bloom' if self._in_bloom else 'not in bloom'}"
        )

    def get_color(self) -> str:
        return self._color

    def set_color(self, color: str) -> None:
        self._color = color

    def is_blooming(self) -> bool:
        return self._in_bloom

    def bloom(self) -> None:
        self._in_bloom = True


class Tree(Plant):
    def __init__(
        self,
        type: str,
        height: float,
        age: int,
        trunk_diameter: float,
        height_delta: float = 1,
        trunk_delta: float = 0.01,
    ) -> None:
        super().__init__(type, height, age, delta=height_delta)
        self._trunk_diameter = trunk_diameter
        self._trunk_delta = trunk_delta

    def __str__(self) -> str:
        return f"{super().__str__()}, {round(self._trunk_diameter, 3)}cm thick"

    def get_trunk_diameter(self) -> float:
        return self._trunk_diameter

    def set_trunk_diameter(self, diameter: float) -> bool:
        if diameter < 0:
            print(
                f"{self._plant.capitalize()}: "
                "Error, height cannot be negative",
                file=stderr,
            )
            return True
        else:
            self._trunk_diameter = diameter
            return False

    def grow(self) -> None:
        super().grow()
        self._trunk_diameter += self._trunk_delta

    def produce_shade(self) -> None:
        print(
            f"Tree {self.get_type()} now produces a shade "
            f"{round(self.get_height(), 3)}cm tall and "
            f"{round(self._trunk_diameter, 3)}cm wide."
        )


class Vegetable(Plant):
    class Month(Enum):
        January = 1
        February = 2
        March = 3
        April = 4
        May = 5
        June = 6
        July = 7
        August = 8
        September = 9
        October = 10
        November = 11
        December = 12

    def __init__(
        self,
        type: str,
        height: float,
        age: int,
        harvest_season: Month,
        nutritional_value: dict[str, int | float | str],
        delta: float = 0.1,
        nutrition_int_delta: int = 1,
        nutrition_float_delta: float = 0.1,
        nutrition_string_delta: str = ", some more stuff probably",
    ) -> None:
        super().__init__(type, height, age, delta=delta)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value
        self._nutrition_int_delta = nutrition_int_delta
        self._nutrition_float_delta = nutrition_float_delta
        self._nutrition_str_delta = nutrition_string_delta

    def __str__(self) -> str:
        return (
            f"{super().__str__()}, "
            f"harvested in {self._harvest_season.__str__().capitalize()}, "
            f"nutritional value: {self._nutritional_value.__str__()}"
        )

    def grow(self) -> None:
        super().grow()
        for k, v in self._nutritional_value.items():
            match v:
                case str():
                    self._nutritional_value[k] = v + self._nutrition_str_delta
                case int():
                    self._nutritional_value[k] = v + self._nutrition_int_delta
                case float():
                    self._nutritional_value[k] = (
                        v + self._nutrition_float_delta
                    )

    def get_nutritional_values(self) -> dict:
        return self._nutritional_value

    def set_nutritional_values(
        self, values: dict[str, int | float | str]
    ) -> None:
        self._nutritional_value = values

    def get_harvest_season(self) -> Month:
        return self._harvest_season

    def set_harvest_season(self, season: Month) -> None:
        self._harvest_season = season


def main() -> None:
    rose = Flower("rose", 6.7, 30, "white", False)
    oak = Tree("oak", 1500, 700, 6700)
    carrot = Vegetable(
        "carrot",
        9,
        24,
        Vegetable.Month.August,
        {
            "Betakarotene": 6000000,
            "Carbohydrates": 4,
            "Protein": 1.2,
            "other shit": "a lot probably",
        },
    )
    print("=== flower ===")
    print(rose)
    print("[asking rose to bloom]")
    rose.bloom()
    print(rose)
    print("=== tree ===")
    print(oak)
    print("[asking oak to produce shade]")
    oak.produce_shade()
    print("=== vegetable ===")
    print(carrot)
    print("[grow + age carrot 20 times]")
    for _ in range(20):
        carrot.grow()
        carrot.age()
    print(carrot)


if __name__ == "__main__":
    main()
