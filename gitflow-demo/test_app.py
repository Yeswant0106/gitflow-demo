from app import add, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_negative_operands():
    assert add(-2, 2) == 0
    assert subtract(0, -3) == 3


def test_subtraction_reverses_addition():
    for a, b in [(0, 0), (-8, 13), (7, -7), (10**30, 1)]:
        assert subtract(add(a, b), b) == a


def test_fractional_values():
    assert add(1.25, 0.5) == 1.75
    assert subtract(0.5, 1.25) == -0.75
