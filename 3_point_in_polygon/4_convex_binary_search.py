"""O(log n) принадлежность точки выпуклому CCW-многоугольнику."""


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def point_in_convex(poly, p):
    # Предусловия: poly CCW, строго выпуклый, poly[0] — самая "нижняя-левая"
    n = len(poly)
    p0 = poly[0]

    # Вне вееров (p0, p1) и (p0, p_{n-1})?
    if cross(sub(poly[1], p0), sub(p, p0)) < 0:
        return False
    if cross(sub(poly[n - 1], p0), sub(p, p0)) > 0:
        return False

    # Бинпоиск сектора: ищем i такой, что cross(p_i - p0, p - p0) >= 0
    # и cross(p_{i+1} - p0, p - p0) < 0
    lo, hi = 1, n - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if cross(sub(poly[mid], p0), sub(p, p0)) >= 0:
            lo = mid
        else:
            hi = mid

    # Сектор — треугольник (p0, poly[lo], poly[hi]). p внутри ⟺ p слева от ребра lo->hi
    return cross(sub(poly[hi], poly[lo]), sub(p, poly[lo])) >= 0


if __name__ == "__main__":
    # CCW, p0 — самая нижняя
    poly = [(0, 0), (5, 0), (6, 3), (3, 5), (0, 4)]
    tests = [(3, 2), (1, 1), (6, 4), (-1, 2), (4, 4)]
    for p in tests:
        print(f"P={p}:", "внутри" if point_in_convex(poly, p) else "снаружи")
