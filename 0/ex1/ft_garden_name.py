#!/usr/bin/env -S python3 ../main.py


def ft_garden_name() -> None:
    try:
        name: str = input("Enter garden name: ")
        print(f"Garden name: {name}")
        print("Status: Growing well!")
    except Exception as _:
        pass
