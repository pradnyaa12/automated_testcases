# tests/test_calculator.py

import pytest
from src.calculator import add, subtract, multiply, divide, power

def test_add():
    assert add(1, 2) == 3
    assert add(-1, 2) == 1
    assert add(-1, -2) == -3

def test_subtract():
    assert subtract(1, 2) == -1
    assert subtract(-1, 2) == -3
    assert subtract(-1, -2) == 1

def test_multiply():
    assert multiply(1, 2) == 2
    assert multiply(-1, 2) == -2
    assert multiply(-1, -2) == 2

def test_divide():
    assert divide(4, 2) == 2.0
    assert divide(-4, 2) == -2.0
    assert divide(-4, -2) == 2.0

    with pytest.raises(ZeroDivisionError):
        divide(4, 0)

def test_power():
    assert power(2, 3) == 8
    assert power(-2, 3) == -8
    assert power(2, -3) == 1/8

    with pytest.raises(ZeroDivisionError):
        power(0, -1)

    with pytest.raises(TypeError):
        power('a', 2)

    with pytest.raises(TypeError):
        power(2, 'a')