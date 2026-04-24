"""Площадь через сумму знаковых треугольников от первой вершины."""


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def area(poly):
    p0 = poly[0]
    s = 0
    for i in range(1, len(poly) - 1):
        # Знаковая площадь треугольника (p0, p_i, p_{i+1})
        s += cross(sub(poly[i], p0), sub(poly[i + 1], p0))
    return abs(s) / 2


if __name__ == "__main__":
    square = [(0, 0), (4, 0), (4, 3), (0, 3)]
    # Невыпуклый "полумесяц" — часть треугольников будет отрицательная
    crescent = [(0, 0), (6, 0), (6, 4), (3, 2), (0, 4)]
    for name, p in [("квадрат", square), ("полумесяц", crescent)]:
        print(f"{name}: S = {area(p)}")
