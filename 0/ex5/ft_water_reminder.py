#!/usr/bin/env -S python3 ../main.py


def ft_water_reminder() -> None:
    try:
        last_watered = int(input("Days since last watering: "))
        if last_watered > 2:
            print("Water the plants!")
        else:
            print("Plants are fine")
    except Exception as e:
        print(f"Exception raised: {e}")
