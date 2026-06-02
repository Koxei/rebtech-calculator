# Unit tests for calculator.py
# Tests each function for expected output and error handling

import pytest
from calculator import add, subtract, multiply, divide, power, square_root, percentage


def test_add_positive():
    assert add(2, 3) == 5

def test_add_negative():
    assert add(-4, 4) == 0

def test_subtract_basic():
    assert subtract(10, 4) == 6

def test_subtract_negative_result():
    assert subtract(0, 5) == -5

def test_multiply_basic():
    assert multiply(3, 4) == 12

def test_multiply_by_zero():
    assert multiply(0, 999) == 0

def test_divide_basic():
    assert divide(10, 2) == 5.0

def test_divide_by_zero_raises():
    with pytest.raises(ValueError):
        divide(10, 0)

def test_power_basic():
    assert power(2, 8) == 256

def test_power_zero_exponent():
    assert power(99, 0) == 1

def test_square_root_basic():
    assert square_root(144) == 12.0

def test_square_root_negative_raises():
    with pytest.raises(ValueError):
        square_root(-1)

def test_percentage_basic():
    assert percentage(50, 200) == 25.0

def test_percentage_zero_total_raises():
    with pytest.raises(ValueError):
        percentage(10, 0)