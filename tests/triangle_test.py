import pytest
from src.triangle import Triangle

triangle_sides = [
    (3, 4, 5, 6),
    (5, 7, 10, 16.25),
    (1, 1, 1, 0.43),
    (4.2, 2.5, 5.0, 5.24)
]


def test_impossible_triangle_exist(a = 3, b = 5, c = 9):
    with pytest.raises(ValueError):
        Triangle(a, b, c)


@pytest.mark.parametrize("a, b, c, expected", triangle_sides)
def test_valid_area(a,b,c, expected):
    triangle = Triangle(a,b,c)

    assert round(triangle.area, 2) == pytest.approx(expected)


@pytest.mark.parametrize("a, b, c, expected", triangle_sides)
def test_valid_perimeter(a,b,c, expected):
    triangle = Triangle(a, b, c)

    assert triangle.perimeter == pytest.approx(a + b + c)