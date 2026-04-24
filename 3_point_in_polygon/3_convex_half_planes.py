"""Принадлежность точки выпуклому многоугольнику через знаки cross, O(n)."""


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def point_in_convex(poly, p):
    n = len(poly)
    sign = 0
    for i in range(n):
        o = orient(poly[i], poly[(i + 1) % n], p)
        if o == 0:
            continue
        if sign == 0:
            sign = o
        elif sign != o:
            return False
    return True


if __name__ == "__main__":
    poly = [(0, 0), (5, 0), (6, 3), (3, 5), (0, 4)]  # CCW, выпуклый
    tests = [(3, 2), (1, 1), (6, 4), (-1, 2), (5, 0)]
    for p in tests:
        print(f"P={p}:", "внутри" if point_in_convex(poly, p) else "снаружи")
