#!/usr/bin/env python3


def input_temperature(temp: str) -> int:
    proposed_temp: int = int(temp)
    if proposed_temp < 0:
        raise ValueError(
            f"temperature {proposed_temp} too low for plants to survive"
        )
    elif proposed_temp > 40:
        raise ValueError(
            f"temperature {proposed_temp} too high for plants to survive"
        )
    else:
        return proposed_temp


def test_temperature() -> None:
    def test(case: str) -> str:
        try:
            return f'"{case}" -> {input_temperature(case)}'
        except Exception as e:
            return f'"{case}" -> {e}'

    print("starting tests...")
    print(f"id: {test('25')}")
    print(f"invalid: {test('abc')}")
    print(f"extreme low: {test('-50')}")
    print(f"extreme high: {test('100')}")
    print("tests complete!")


if __name__ == "__main__":
    test_temperature()
