import pytest
from calc.operations import calculate

def test_add():
    assert calculate(3, "+", 7) == 10

def test_sub():
    assert calculate(10, "-", 8) == 2

def test_multiply():
    assert calculate(8, "*", 8) == 64

def test_div():
    assert calculate(99, "/", 11) == 9

def test_div_by_0():
    with pytest.raises(ZeroDivisionError):
        calculate(5, "/", 0)