"""Площадь простого многоугольника по формуле Гаусса (shoelace)."""


def signed_area(poly):
    n = len(poly)
    s = 0
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        s += x1 * y2 - x2 * y1
    return s / 2


def area(poly):
    return abs(signed_area(poly))


if __name__ == "__main__":
    square = [(0, 0), (4, 0), (4, 3), (0, 3)]
    triangle = [(0, 0), (5, 0), (0, 4)]
    # Невыпуклый — "стрелка"
    arrow = [(0, 0), (4, 0), (2, 2), (4, 4), (0, 4)]

    for name, p in [("квадрат", square), ("треугольник", triangle), ("невыпуклый", arrow)]:
        print(f"{name}: S = {area(p)}, знаковая = {signed_area(p)}")
