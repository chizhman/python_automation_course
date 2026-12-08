import pytest
from src.square import Square

square_sides = [
    (3, 9),
    (5, 25),
    (1, 1),
    (1234, 1522756)
]

@pytest.mark.parametrize('a, expected', square_sides)
def test_valid_area(a, expected):
    square = Square(a)
    assert square.area == pytest.approx(expected)


def test_square_side_is_negative():
    with pytest.raises(ValueError):
        Square(side_a = -3)