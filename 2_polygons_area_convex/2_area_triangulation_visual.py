"""Визуализация разбиения многоугольника на знаковые треугольники от p0."""
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


if __name__ == "__main__":
    poly = [(0, 0), (6, 0), (6, 4), (3, 2), (0, 4)]
    p0 = poly[0]

    fig, ax = plt.subplots(figsize=(9, 7))
    total = 0
    for i in range(1, len(poly) - 1):
        tri = [p0, poly[i], poly[i + 1]]
        signed = cross(sub(poly[i], p0), sub(poly[i + 1], p0)) / 2
        total += signed
        color = "tab:green" if signed >= 0 else "tab:red"
        ax.add_patch(Polygon(tri, closed=True, alpha=0.35, facecolor=color, edgecolor=color))
        cx = sum(p[0] for p in tri) / 3
        cy = sum(p[1] for p in tri) / 3
        ax.text(cx, cy, f"{signed:+.1f}", ha="center", fontsize=11)

    xs = [p[0] for p in poly] + [poly[0][0]]
    ys = [p[1] for p in poly] + [poly[0][1]]
    ax.plot(xs, ys, "-o", color="black", lw=2)
    for i, p in enumerate(poly):
        ax.text(p[0] - 0.25, p[1] + 0.2, f"p{i}", fontsize=12)

    ax.set_title(f"Сумма знаковых площадей = {total}  →  S = {abs(total)}")
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.3)
    plt.show()
