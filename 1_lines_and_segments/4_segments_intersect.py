"""Пересекаются ли два отрезка AB и CD."""


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def on_segment(a, b, p):
    # Считаем, что p уже коллинеарна ab
    return (min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and
            min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))


def segments_intersect(a, b, c, d):
    d1 = orient(c, d, a)
    d2 = orient(c, d, b)
    d3 = orient(a, b, c)
    d4 = orient(a, b, d)

    # Общий случай: точки по разные стороны с обеих сторон
    if d1 * d2 < 0 and d3 * d4 < 0:
        return True

    # Вырожденные случаи: одна из точек лежит на чужой прямой
    if d1 == 0 and on_segment(c, d, a):
        return True
    if d2 == 0 and on_segment(c, d, b):
        return True
    if d3 == 0 and on_segment(a, b, c):
        return True
    if d4 == 0 and on_segment(a, b, d):
        return True

    return False


if __name__ == "__main__":
    cases = [
        ((0, 0), (4, 4), (0, 4), (4, 0)),  # классический X
        ((0, 0), (4, 0), (5, 0), (9, 0)),  # коллинеарны, не перекрываются
        ((0, 0), (4, 0), (2, 0), (6, 0)),  # коллинеарны, перекрываются
        ((0, 0), (4, 0), (2, 0), (2, 3)),  # касание в одной точке
        ((0, 0), (2, 2), (3, 3), (5, 5)),  # на одной прямой, не пересекаются
    ]
    for a, b, c, d in cases:
        print(f"{a}-{b} vs {c}-{d}:", segments_intersect(a, b, c, d))
