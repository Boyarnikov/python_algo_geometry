"""Дальняя пара точек: выпуклая оболочка + вращающиеся каверзы, O(n log n)."""


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def convex_hull(points):
    pts = sorted(set(points))
    if len(pts) < 2:
        return pts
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


def area2(a, b, c):
    # Удвоенная знаковая площадь треугольника abc
    return abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))


def dist2(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def farthest_pair(points):
    hull = convex_hull(points)
    m = len(hull)
    if m < 2:
        return None, 0.0
    if m == 2:
        return (hull[0], hull[1]), dist2(hull[0], hull[1]) ** 0.5

    j = 1
    best = (hull[0], hull[1])
    best_d = dist2(*best)
    for i in range(m):
        ni = (i + 1) % m
        while area2(hull[i], hull[ni], hull[(j + 1) % m]) > area2(hull[i], hull[ni], hull[j]):
            j = (j + 1) % m
        for pair in ((hull[i], hull[j]), (hull[ni], hull[j])):
            d = dist2(*pair)
            if d > best_d:
                best_d = d; best = pair
    return best, best_d ** 0.5


if __name__ == "__main__":
    points = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4)]
    pair, d = farthest_pair(points)
    print(f"Пара: {pair}, расстояние: {d:.4f}")
