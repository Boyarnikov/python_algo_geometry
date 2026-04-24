"""Выпуклый многоугольник как пересечение полуплоскостей."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


if __name__ == "__main__":
    poly = [(0, 0), (5, 0), (6, 3), (3, 5), (0, 4)]
    tests = [(3, 2), (1, 1), (6, 4), (-1, 2)]

    xs = np.linspace(-2, 8, 400)
    ys = np.linspace(-2, 7, 400)
    X, Y = np.meshgrid(xs, ys)

    # Накопим маску: каждая точка должна быть слева от каждого ребра
    inside = np.ones_like(X, dtype=bool)
    n = len(poly)
    for i in range(n):
        a = poly[i]; b = poly[(i + 1) % n]
        cross = (b[0] - a[0]) * (Y - a[1]) - (b[1] - a[1]) * (X - a[0])
        inside &= cross >= 0

    fig, ax = plt.subplots(figsize=(9, 7))
    ax.contourf(X, Y, inside.astype(int), levels=[-0.5, 0.5, 1.5],
                colors=["#f7f7f7", "#c7e9c0"])
    ax.add_patch(Polygon(poly, closed=True, fill=False, edgecolor="black", lw=2))

    for p in tests:
        n = len(poly)
        is_in = True
        sign = 0
        for i in range(n):
            o = orient(poly[i], poly[(i + 1) % n], p)
            if o == 0: continue
            if sign == 0: sign = o
            elif sign != o: is_in = False; break
        ax.plot(*p, "o", color="green" if is_in else "red", markersize=12)
        ax.text(p[0] + 0.1, p[1] + 0.2, str(p), fontsize=10)

    ax.set_title("Выпуклый многоугольник = пересечение полуплоскостей")
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.3)
    plt.show()
