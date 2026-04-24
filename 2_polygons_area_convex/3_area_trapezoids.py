"""Площадь многоугольника методом трапеций (каждое ребро → трапеция до Ox)."""


def area(poly):
    n = len(poly)
    s = 0
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        # Знаковая площадь трапеции между ребром и Ox
        s += (x1 - x2) * (y1 + y2)
    return abs(s) / 2


if __name__ == "__main__":
    square = [(0, 0), (4, 0), (4, 3), (0, 3)]
    pentagon = [(1, 1), (5, 0), (6, 3), (4, 5), (0, 4)]
    for name, p in [("квадрат", square), ("пятиугольник", pentagon)]:
        print(f"{name}: S = {area(p)}")
