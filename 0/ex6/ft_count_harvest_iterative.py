#!/usr/bin/env -S python3 ../main.py


def ft_count_harvest_iterative() -> None:
    try:
        for i in range(1, int(input("Days until harvest: ")) + 1):
            print(f"Day {i}")
        print("Harvest time!")
    except Exception as e:
        print(f"Exception raised: {e}")
