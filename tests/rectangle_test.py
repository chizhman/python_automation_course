import pytest
from src.rectangle import Rectangle

rectangle_sides = [
    (3, 4, 12),
    (5, 7, 35),
    (1, 1, 1),
    (4.2, 2.5, 10.5)
]


@pytest.mark.parametrize("a, b, expected", rectangle_sides)
def test_valid_rectangle_area(a, b, expected):
    rectangle = Rectangle(a, b)

    assert rectangle.area == pytest.approx(expected)


def test_invalid_rectangle_area():
    with pytest.raises(ValueError):
        Rectangle(0, 5)


def test_invalid_area_negative_side():
    with pytest.raises(ValueError):
        Rectangle(-4, 5)


@pytest.mark.parametrize("a, b, expected", rectangle_sides)
def test_area_scaling_with_side_scaling(a, b, expected):
    rectangle1 = Rectangle(a, b)
    rectangle2 = Rectangle(4 * a, b)

    assert rectangle2.area == pytest.approx(4 * rectangle1.area)