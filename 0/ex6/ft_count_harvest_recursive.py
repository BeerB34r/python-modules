#!/usr/bin/env -S python3 ../main.py


def ft_count_harvest_recursive() -> None:
    def next_day(i: int, depth: int) -> None:
        print(f"Day {i}")
        if i < depth:
            next_day(i + 1, depth)
        else:
            print("Harvest time!")

    try:
        next_day(1, int(input("Days until harvest: ")))
    except Exception as e:
        print(f"Exception raised: {e}")
