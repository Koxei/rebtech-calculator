import calculator


def test_smoke_all_functions_run():
    calculator.add(1, 1)
    calculator.subtract(1, 1)
    calculator.multiply(1, 1)
    calculator.divide(1, 1)
    calculator.power(2, 2)
    calculator.square_root(4)
    calculator.percentage(1, 100)


def test_smoke_no_unexpected_exceptions():
    try:
        calculator.add(999, 999)
        calculator.multiply(-5, 5)
        calculator.square_root(0)
    except Exception as e:
        raise AssertionError(f"Unexpected exception during smoke test: {e}")