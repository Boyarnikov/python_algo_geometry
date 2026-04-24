"""Принадлежность точки через число оборотов (winding number)."""


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def winding_number(poly, p):
    wn = 0
    n = len(poly)
    for i in range(n):
        a = poly[i]; b = poly[(i + 1) % n]
        if a[1] <= p[1]:
            if b[1] > p[1] and orient(a, b, p) > 0:
                wn += 1
        else:
            if b[1] <= p[1] and orient(a, b, p) < 0:
                wn -= 1
    return wn


def point_in_polygon(poly, p):
    return winding_number(poly, p) != 0


if __name__ == "__main__":
    poly = [(0, 0), (6, 0), (6, 4), (3, 2), (0, 4)]
    tests = [(3, 1), (3, 3), (5, 3), (7, 2), (1, 1)]
    for p in tests:
        wn = winding_number(poly, p)
        print(f"P={p}: wn={wn} ->", "внутри" if wn != 0 else "снаружи")
