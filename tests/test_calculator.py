from src.calculator import Calculator

def test_add_two_positive_numbers():
    calc = Calculator()
    assert calc.add(2, 3) == 5
