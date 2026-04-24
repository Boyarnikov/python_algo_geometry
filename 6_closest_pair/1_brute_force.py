"""Ближайшая пара точек — прямой перебор, O(n^2)."""


def dist2(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def closest_pair_brute(points):
    n = len(points)
    best = None
    best_d = float("inf")
    for i in range(n):
        for j in range(i + 1, n):
            d = dist2(points[i], points[j])
            if d < best_d:
                best_d = d
                best = (points[i], points[j])
    return best, best_d ** 0.5


if __name__ == "__main__":
    points = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4)]
    pair, d = closest_pair_brute(points)
    print(f"Пара: {pair}, расстояние: {d:.4f}")
