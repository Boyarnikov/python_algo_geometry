"""Визуализация формулы Пика: решётка + подсвеченные граничные и внутренние точки."""
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from math import gcd


def area(poly):
    n = len(poly)
    s = 0
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2


def is_on_segment(a, b, p):
    c = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    if c != 0:
        return False
    return (min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and
            min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))


def point_in_polygon(poly, p):
    # Ray casting: проверка чётности пересечений
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if (y1 > p[1]) != (y2 > p[1]):
            x_cross = x1 + (p[1] - y1) * (x2 - x1) / (y2 - y1)
            if p[0] < x_cross:
                inside = not inside
    return inside


if __name__ == "__main__":
    poly = [(0, 0), (6, 0), (6, 4), (3, 2), (0, 4)]

    xmin = min(p[0] for p in poly) - 1
    xmax = max(p[0] for p in poly) + 1
    ymin = min(p[1] for p in poly) - 1
    ymax = max(p[1] for p in poly) + 1

    boundary = []
    interior = []
    outside = []

    for x in range(xmin, xmax + 1):
        for y in range(ymin, ymax + 1):
            on_boundary = any(
                is_on_segment(poly[i], poly[(i + 1) % len(poly)], (x, y))
                for i in range(len(poly))
            )
            if on_boundary:
                boundary.append((x, y))
            elif point_in_polygon(poly, (x, y)):
                interior.append((x, y))
            else:
                outside.append((x, y))

    S = area(poly); B = len(boundary); I = len(interior)

    fig, ax = plt.subplots(figsize=(9, 7))
    ax.add_patch(Polygon(poly, closed=True, alpha=0.2, facecolor="tab:blue"))
    xs = [p[0] for p in poly] + [poly[0][0]]
    ys = [p[1] for p in poly] + [poly[0][1]]
    ax.plot(xs, ys, "-", color="tab:blue", lw=2)

    if outside:
        ax.plot([p[0] for p in outside], [p[1] for p in outside], ".", color="lightgrey", markersize=8)
    if boundary:
        ax.plot([p[0] for p in boundary], [p[1] for p in boundary], "s", color="tab:orange", markersize=9)
    if interior:
        ax.plot([p[0] for p in interior], [p[1] for p in interior], "o", color="tab:green", markersize=9)

    ax.set_title(f"Пик: S = I + B/2 - 1  →  {S} = {I} + {B}/2 - 1")
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.3)
    plt.show()
