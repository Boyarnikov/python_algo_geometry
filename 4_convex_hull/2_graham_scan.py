"""Алгоритм Грэхема — O(n log n)."""
from functools import cmp_to_key


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def convex_hull_graham(points):
    n = len(points)
    if n < 3:
        return list(points)

    p0 = min(points, key=lambda p: (p[1], p[0]))

    def cmp(a, b):
        o = orient(p0, a, b)
        if o != 0:
            return -o  # CCW → a раньше
        # Коллинеарные: ближе к p0 раньше
        da = (a[0] - p0[0]) ** 2 + (a[1] - p0[1]) ** 2
        db = (b[0] - p0[0]) ** 2 + (b[1] - p0[1]) ** 2
        return da - db

    rest = [p for p in points if p != p0]
    rest.sort(key=cmp_to_key(cmp))

    stack = [p0, rest[0]]
    for p in rest[1:]:
        while len(stack) >= 2 and orient(stack[-2], stack[-1], p) <= 0:
            stack.pop()
        stack.append(p)
    return stack


if __name__ == "__main__":
    points = [(0, 0), (4, 0), (4, 3), (0, 3), (2, 1), (3, 2), (1, 2), (2, 0)]
    print("Оболочка:", convex_hull_graham(points))
