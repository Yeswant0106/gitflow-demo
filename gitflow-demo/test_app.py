from app import add, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_negative_operands():
    assert add(-2, 2) == 0
    assert subtract(0, -3) == 3
