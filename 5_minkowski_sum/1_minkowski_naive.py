"""Наивная сумма Минковского через перебор + выпуклая оболочка."""
from functools import cmp_to_key


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def convex_hull(points):
    pts = sorted(set(points))
    if len(pts) < 3:
        return pts
    # Andrew's monotone chain: строим нижнюю и верхнюю полуоболочки
    lower = []
    for p in pts:
        while len(lower) >= 2 and orient(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and orient(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def minkowski_naive(A, B):
    # Множество всех попарных сумм → выпуклая оболочка
    sums = [(a[0] + b[0], a[1] + b[1]) for a in A for b in B]
    return convex_hull(sums)


if __name__ == "__main__":
    A = [(0, 0), (2, 0), (2, 2), (0, 2)]
    B = [(0, 0), (1, 0), (0, 1)]
    print("A (+) B =", minkowski_naive(A, B))
