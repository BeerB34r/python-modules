#!/usr/bin/env -S python3 ../main.py


def ft_plant_age() -> None:
    try:
        age: int = int(input("Enter plant age in days: "))
        if age > 60:
            print("Plant is ready to harvest!")
        else:
            print("Plant needs time to grow.")
    except Exception as e:
        print(f"Exception raised: {e}")
