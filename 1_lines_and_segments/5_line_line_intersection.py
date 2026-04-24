"""Точка пересечения двух прямых, заданных парой точек каждая."""


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def line_intersection(p1, p2, p3, p4):
    # Ищем точку P = p1 + t*(p2 - p1), такую что она на прямой p3p4
    r = sub(p2, p1)
    s = sub(p4, p3)
    denom = cross(r, s)
    if denom == 0:
        # Прямые параллельны (возможно совпадают)
        return None
    t = cross(sub(p3, p1), s) / denom
    return (p1[0] + t * r[0], p1[1] + t * r[1])


if __name__ == "__main__":
    cases = [
        ((0, 0), (4, 4), (0, 4), (4, 0)),   # X
        ((0, 0), (4, 0), (0, 2), (4, 2)),   # параллельны
        ((0, 0), (1, 1), (2, 0), (3, 1)),   # параллельны
        ((0, 0), (2, 1), (1, 0), (1, 5)),   # наклонная и вертикаль
    ]
    for p1, p2, p3, p4 in cases:
        p = line_intersection(p1, p2, p3, p4)
        print(f"{p1}-{p2}  x  {p3}-{p4}:  {p}")
