#!/usr/bin/env -S python3 ../main.py


def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    amount: str | None = None
    match unit:
        case "packets":
            amount = f"{quantity} packets available"
        case "grams":
            amount = f"{quantity} grams total"
        case "area":
            amount = f"covers {quantity} square meters"
    if amount:
        print(f"{seed_type.capitalize()} seeds: {amount} ")
    else:
        print("Unknown unit type")
