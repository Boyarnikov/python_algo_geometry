"""Ближайшая пара точек — O(n log^2 n) разделяй-и-властвуй."""


def dist2(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def brute(points):
    n = len(points)
    best = (points[0], points[1])
    best_d = dist2(*best)
    for i in range(n):
        for j in range(i + 1, n):
            d = dist2(points[i], points[j])
            if d < best_d:
                best_d = d; best = (points[i], points[j])
    return best, best_d


def rec(points_x):
    # points_x — отсортированный по x
    n = len(points_x)
    if n <= 3:
        return brute(points_x)

    mid = n // 2
    mid_x = points_x[mid][0]

    left = rec(points_x[:mid])
    right = rec(points_x[mid:])
    best, best_d = left if left[1] < right[1] else right

    # Полоса шириной 2d вокруг линии раздела
    strip = [p for p in points_x if (p[0] - mid_x) ** 2 < best_d]
    strip.sort(key=lambda p: p[1])

    # Проверяем для каждой точки только следующих в полосе, пока dy^2 < best_d
    for i in range(len(strip)):
        j = i + 1
        while j < len(strip) and (strip[j][1] - strip[i][1]) ** 2 < best_d:
            d = dist2(strip[i], strip[j])
            if d < best_d:
                best_d = d; best = (strip[i], strip[j])
            j += 1
    return best, best_d


def closest_pair(points):
    pts = sorted(points)
    best, best_d = rec(pts)
    return best, best_d ** 0.5


if __name__ == "__main__":
    points = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4)]
    pair, d = closest_pair(points)
    print(f"Пара: {pair}, расстояние: {d:.4f}")
