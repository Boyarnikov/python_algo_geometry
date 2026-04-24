"""Проверка простого многоугольника на выпуклость через знаки cross."""


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def is_convex(poly):
    n = len(poly)
    sign = 0
    for i in range(n):
        o = orient(poly[i], poly[(i + 1) % n], poly[(i + 2) % n])
        if o == 0:
            continue
        if sign == 0:
            sign = o
        elif sign != o:
            return False
    return True


if __name__ == "__main__":
    convex = [(0, 0), (4, 0), (5, 3), (2, 5), (-1, 3)]
    non_convex = [(0, 0), (4, 0), (4, 4), (2, 2), (0, 4)]
    print("выпуклый:", is_convex(convex))
    print("невыпуклый:", is_convex(non_convex))
