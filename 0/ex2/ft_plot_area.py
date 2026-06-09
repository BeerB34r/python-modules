#!/usr/bin/env -S python3 ../main.py


def ft_plot_area() -> None:
    try:
        length: int = int(input("Enter length: "))
        width: int = int(input("Enter width: "))
        print(f"Plot area: {length * width}")
    except Exception as e:
        print(f"Exception raised: {e}")
