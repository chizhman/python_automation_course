import pytest
from src.circle import Circle

circle_radius = [3, 5, 1, 4.2]


@pytest.mark.parametrize("r", circle_radius)
def test_area_scaling_with_radius_scaling(r):
    circle1 = Circle(r)
    circle2 = Circle(4 * r)

    assert circle2.area == pytest.approx(16 * circle1.area)


def test_non_number_radius_error():
    with pytest.raises(TypeError):
        Circle("2")