#!/usr/bin/env -S python3 ../main.py


def ft_harvest_total() -> None:
    try:
        total: int = 0
        for i in range(1, 4):
            total += int(input(f"Day {i} harvest: "))
        print(f"Total harvest: {total}")
    except Exception as e:
        print(f"Exception raised: {e}")
