"""Алгоритм Джарвиса (gift wrapping) — O(n * h)."""


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def convex_hull_jarvis(points):
    n = len(points)
    if n < 3:
        return list(points)

    # Старт — самая нижняя (при равенстве — самая левая) точка
    start = min(range(n), key=lambda i: (points[i][1], points[i][0]))
    hull = []
    current = start
    while True:
        hull.append(points[current])
        # Ищем точку, правее всех относительно направления current -> next_p
        next_p = (current + 1) % n
        for q in range(n):
            if q == current:
                continue
            o = orient(points[current], points[next_p], points[q])
            if o < 0 or (o == 0 and
                         (points[q][0] - points[current][0]) ** 2 +
                         (points[q][1] - points[current][1]) ** 2 >
                         (points[next_p][0] - points[current][0]) ** 2 +
                         (points[next_p][1] - points[current][1]) ** 2):
                next_p = q
        current = next_p
        if current == start:
            break
    return hull


if __name__ == "__main__":
    points = [(0, 0), (4, 0), (4, 3), (0, 3), (2, 1), (3, 2), (1, 2), (2, 0)]
    hull = convex_hull_jarvis(points)
    print("Оболочка:", hull)
