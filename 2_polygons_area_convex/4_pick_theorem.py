"""Формула Пика: S = I + B/2 - 1 для многоугольника с целочисленными вершинами."""
from math import gcd


def boundary_points(poly):
    # Количество целых точек на границе: сумма gcd(|dx|, |dy|) по всем рёбрам
    n = len(poly)
    b = 0
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        b += gcd(abs(x2 - x1), abs(y2 - y1))
    return b


def area(poly):
    n = len(poly)
    s = 0
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2


def interior_points(poly):
    # S = I + B/2 - 1  =>  I = S - B/2 + 1
    S = area(poly)
    B = boundary_points(poly)
    return int(S - B / 2 + 1)


if __name__ == "__main__":
    tests = [
        [(0, 0), (4, 0), (4, 3), (0, 3)],          # прямоугольник
        [(0, 0), (5, 0), (0, 4)],                  # треугольник
        [(0, 0), (6, 0), (6, 4), (3, 2), (0, 4)],  # невыпуклый
    ]
    for poly in tests:
        S = area(poly); B = boundary_points(poly); I = interior_points(poly)
        print(f"{poly}")
        print(f"  S = {S}, граничных точек B = {B}, внутренних I = {I}")
        print(f"  проверка: I + B/2 - 1 = {I + B / 2 - 1}")
