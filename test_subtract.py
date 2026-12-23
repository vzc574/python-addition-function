from calculator import subtract


def test_subtract_positive_numbers():
    assert subtract(8, 3) == 5


def test_subtract_negative_numbers():
    assert subtract(-8, -3) == -5


def test_subtract_zero():
    assert subtract(7, 0) == 7


def test_subtract_result_below_zero():
    assert subtract(3, 8) == -5
