import pytest

from src.rectangle import Rectangle
from src.triangle import Triangle


def test_area_rectangle_and_triangle():
    rectangle = Rectangle(2,7)
    triangle = Triangle(3,5,4)

    assert triangle.add_area(rectangle) == pytest.approx(20)