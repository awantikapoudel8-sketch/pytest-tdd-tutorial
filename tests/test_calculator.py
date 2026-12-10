import pytest
from src.calculator import Calculator

def test_add_two_positive_numbers():
    assert Calculator().add(2, 3) == 5

def test_add_negative_numbers():
    assert Calculator().add(-2, -3) == -5

def test_subtract():
    assert Calculator().subtract(10, 4) == 6

def test_multiply():
    assert Calculator().multiply(3, 4) == 12

def test_divide():
    assert Calculator().divide(10, 2) == 5

def test_divide_by_zero():
    with pytest.raises(ValueError):
        Calculator().divide(10, 0)

def test_multiply_by_zero():
    assert Calculator().multiply(5, 0) == 0
