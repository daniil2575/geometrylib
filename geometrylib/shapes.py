from __future__ import annotations
from dataclasses import dataclass
from typing import Protocol, runtime_checkable
import math




@runtime_checkable
class SupportsArea(Protocol):
    """любой объект с методом area() → float.
    позволяет вычислять площадь без знания конкретного типа фигуры.
    """


    def area(self) -> float:
        ...




def compute_area(shape: SupportsArea) -> float:
    """Возвращает площадь фигуры, не зная её типа во время компиляции.
    Принимает любой объект, реализующий метод area()
    """
    if not isinstance(shape, SupportsArea):
        if hasattr(shape, "area") and callable(shape.area):
            return float(shape.area())
        raise TypeError("Object must implement area() method")
    return float(shape.area())




@dataclass(frozen=True, slots=True)
class Circle:
    radius: float


    def __post_init__(self) -> None:
        if not math.isfinite(self.radius) or self.radius < 0:
            raise ValueError("Radius must be a finite non-negative number")


    def area(self) -> float:
        return math.pi * self.radius * self.radius




@dataclass(frozen=True, slots=True)
class Triangle:
    a: float
    b: float
    c: float


    def __post_init__(self) -> None:
        sides = (self.a, self.b, self.c)
        if any((not math.isfinite(s)) or (s <= 0) for s in sides):
            raise ValueError("Sides must be finite positive numbers")
        x, y, z = sorted(sides)
        if x + y <= z: #ловит вырожденный треугольник
            raise ValueError("Triangle inequality violated")


    def area(self) -> float:
        #Формула Герона
        s = (self.a + self.b + self.c) / 2.0
        area_sq = s * (s - self.a) * (s - self.b) * (s - self.c)
        #защищает от крошечных отрицательных из-за округления
        return math.sqrt(max(area_sq, 0.0))


    def is_right(self, *, rel_tol: float = 1e-9, abs_tol: float = 1e-12) -> bool:
        """Возвращает True, если треугольник прямоугольный
        Использует допуски для чисел с плавающей точкой
        """
        a, b, c = sorted((self.a, self.b, self.c))
        return math.isclose(c * c, a * a + b * b, rel_tol=rel_tol, abs_tol=abs_tol)




__all__ = ["Circle", "Triangle", "compute_area", "SupportsArea"]