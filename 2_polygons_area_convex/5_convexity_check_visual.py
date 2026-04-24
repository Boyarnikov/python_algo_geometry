"""Визуализация проверки на выпуклость: в каждой вершине — знак поворота."""
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def is_convex(poly):
    n = len(poly)
    sign = 0
    bad = None
    for i in range(n):
        o = orient(poly[i], poly[(i + 1) % n], poly[(i + 2) % n])
        if o == 0:
            continue
        if sign == 0:
            sign = o
        elif sign != o:
            bad = (i + 1) % n
            return False, bad
    return True, None


def show(ax, poly, title):
    ok, bad = is_convex(poly)
    ax.add_patch(Polygon(poly, closed=True, alpha=0.25,
                         facecolor="tab:green" if ok else "tab:red"))
    xs = [p[0] for p in poly] + [poly[0][0]]
    ys = [p[1] for p in poly] + [poly[0][1]]
    ax.plot(xs, ys, "-o", color="black", lw=2)

    n = len(poly)
    for i in range(n):
        o = orient(poly[i], poly[(i + 1) % n], poly[(i + 2) % n])
        sym = {1: "+", -1: "−", 0: "0"}[o]
        color = {1: "tab:green", -1: "tab:red", 0: "grey"}[o]
        mid = poly[(i + 1) % n]
        ax.text(mid[0] + 0.2, mid[1] + 0.2, sym, fontsize=16, color=color, weight="bold")

    if bad is not None:
        ax.plot(*poly[bad], "X", color="red", markersize=20)

    ax.set_title(f"{title}: {'выпуклый' if ok else 'НЕ выпуклый'}")
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.3)


if __name__ == "__main__":
    convex = [(0, 0), (4, 0), (5, 3), (2, 5), (-1, 3)]
    non_convex = [(0, 0), (4, 0), (4, 4), (2, 2), (0, 4)]

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    show(axes[0], convex, "пример 1")
    show(axes[1], non_convex, "пример 2")
    plt.tight_layout()
    plt.show()
