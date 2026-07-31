#!/usr/bin/env python3


def input_temperature(temp: str) -> int:
    return int(temp)


def test_temperature() -> None:
    def test(case: str) -> str:
        try:
            return f'"{case}" -> {input_temperature(case)}'
        except Exception as e:
            return f'"{case}" -> {e}'

    print("starting tests...")
    print(f"id: {test('25')}")
    print(f"invalid: {test('abc')}")
    print("tests complete!")


if __name__ == "__main__":
    test_temperature()
