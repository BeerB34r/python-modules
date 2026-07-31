#!/usr/bin/env python3
from collections.abc import Callable
from enum import Enum
from sys import stderr


class IO:
    from typing import TypeVar

    T = TypeVar("T")

    def __class_getitem__(cls, key: T) -> T:
        return key


class Plant:
    class _StatisticsManager:
        def __init__(self) -> None:
            self.__grow_count = 0
            self.__age_count = 0
            self.__show_count = 0

        def __str__(self) -> str:
            return (
                f"Stats: {self.__grow_count} grow()"
                f", {self.__age_count} age()"
                f", {self.__show_count} show()"
            )

        def increment_grow(self) -> None:
            self.__grow_count += 1

        def increment_age(self) -> None:
            self.__age_count += 1

        def increment_show(self) -> None:
            self.__show_count += 1

    def __init__(
        self, plant: str, height: float, age: int, delta: float = 0.1
    ) -> None:
        self._stats = self._StatisticsManager()
        self._plant = plant
        if self.set_height(height):
            raise ValueError(f"Negative height disallowed ({height})")
        if self.set_age(age):
            raise ValueError(f"Negative age disallowed ({age})")
        self._delta = delta

    # this is a hell function, dont look at it
    @staticmethod
    def use_stat(stat: str) -> Callable:
        def decorator(func: Callable) -> Callable:
            def wrap(s, *a, **ka) -> Callable:  # noqa: ANN001, ANN002, ANN003
                s._stats.__getattribute__("increment_" + stat)()
                return func(s, *a, **ka)

            return wrap

        return decorator

    def __str__(self) -> str:
        return (
            f"{self._plant.capitalize()}: "
            f"{round(self._height, 3)}cm, {self._age} days old"
        )

    def display_stats(self) -> IO[None]:
        print(self._stats)

    @use_stat("show")
    def show(self) -> IO[None]:
        print(self)

    @use_stat("grow")
    def grow(self) -> None:
        self._height += self._delta

    @use_stat("age")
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

    @staticmethod
    def is_year(days: int) -> bool:
        return True if days >= 365 else False

    @classmethod
    def new(cls) -> "Plant":
        return cls("unknown", 0, 0)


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
    class _StatisticsManager(Plant._StatisticsManager):
        def __init__(self) -> None:
            super().__init__()
            self.__shade_count = 0

        def __str__(self) -> str:
            return f"{super().__str__()}, {self.__shade_count} produce_shade()"

        def increment_shade(self) -> None:
            self.__shade_count += 1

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

    def set_trunk_diameter(self, diameter: float) -> None:
        self._trunk_diameter = diameter

    def grow(self) -> None:
        super().grow()
        self._trunk_diameter += self._trunk_delta

    @Plant.use_stat("shade")
    def produce_shade(self) -> IO[None]:
        print(
            f"Tree {self._plant} now produces a shade "
            f"{round(self._height, 3)}cm tall and "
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
            f"harvested in {self._harvest_season.name}, "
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


class Seed(Flower):
    def __init__(
        self,
        type: str,
        height: float,
        age: int,
        color: str,
        in_bloom: bool,
        seed_count: int,
        delta: float = 0.1,
    ) -> None:
        super().__init__(type, height, age, color, in_bloom, delta=delta)
        self._seed_count = seed_count

    def __str__(self) -> str:
        if self._in_bloom:
            return f"{super().__str__()}, contains {self._seed_count} seeds"
        else:
            return str(super())

    def get_seed_count(self) -> int:
        return self._seed_count if self._in_bloom else 0


def display_stats(plant: Plant) -> None:
    plant.display_stats()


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
    oak.show()
    print("[asking oak to produce shade]")
    oak.produce_shade()
    display_stats(oak)
    print("=== vegetable ===")
    carrot.show()
    print("[grow + age carrot 20 times]")
    for _ in range(20):
        carrot.grow()
        carrot.age()
    carrot.show()
    display_stats(carrot)
    print("=== anon ===")
    anon = Plant.new()
    anon.show()
    display_stats(anon)


if __name__ == "__main__":
    main()
