#!/usr/bin/env python3


def garden_operations(operation_number: int) -> None:
    match operation_number:
        case 0:
            int("casting a string to int")
        case 1:
            _ = 5 / 0
        case 2:
            open("this is a file that doesn't exist")
        case 3:
            _ = 5 + "sigma"


def test_error_types() -> None:
    def test(case: int) -> str:
        try:
            return f"{case} -> {garden_operations(case)}"
        except ValueError as e:
            return f"{case} -> ValueError: {e}"
        except ZeroDivisionError as e:
            return f"{case} -> ZeroDivisionError: {e}"
        except FileNotFoundError as e:
            return f"{case} -> FileNotFoundError: {e}"
        except TypeError as e:
            return f"{case} -> TypeError: {e}"
        except Exception as e:
            return f'"{case}" -> {e}'

    print("starting tests...")
    for i in range(0, 5):
        print(test(i))
    print("tests complete!")


if __name__ == "__main__":
    test_error_types()
