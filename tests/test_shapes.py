import math
import pytest
from geometrylib import Circle, Triangle, compute_area


def test_circle_area_basic():
    assert math.isclose(compute_area(Circle(0.0)), 0.0)
    assert math.isclose(compute_area(Circle(1.0)), math.pi)
    assert math.isclose(Circle(2.0).area(), 4.0 * math.pi)


def test_circle_invalid():
    for r in (-1, float("inf"), float("nan")):
        with pytest.raises(ValueError):
            Circle(r)


def test_triangle_area_and_right():
    t = Triangle(3, 4, 5)
    assert math.isclose(t.area(), 6.0)
    assert t.is_right()


def test_triangle_near_right_tolerant():
    # Почти прямоугольный треугольник
    t = Triangle(0.3, 0.4, 0.5 + 1e-12)
    assert t.is_right(abs_tol=1e-9)


def test_triangle_invalid_sides():
    with pytest.raises(ValueError):
        Triangle(1, 1, 3) # нарушено неравенство треугольника
    with pytest.raises(ValueError):
        Triangle(0, 1, 1) # нулевая сторона


def test_duck_typing_custom_shape():
    class Hexagon:
        def __init__(self, s: float) -> None:
            self.s = s

        def area(self) -> float:
            return (3 * math.sqrt(3) / 2.0) * self.s * self.s

    h = Hexagon(2)
    assert math.isclose(compute_area(h), (3 * math.sqrt(3) / 2.0) * 4.0)