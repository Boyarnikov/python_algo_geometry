"""Визуализация: суммарный угол от точки до вершин даёт winding number."""
import math
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon


def signed_angle(u, v):
    # Знаковый угол от u к v в диапазоне (-pi, pi]
    return math.atan2(u[0] * v[1] - u[1] * v[0], u[0] * v[0] + u[1] * v[1])


def winding_by_angle(poly, p):
    # Классическое определение: сумма знаковых углов / (2π)
    total = 0
    n = len(poly)
    for i in range(n):
        a = (poly[i][0] - p[0], poly[i][1] - p[1])
        b = (poly[(i + 1) % n][0] - p[0], poly[(i + 1) % n][1] - p[1])
        total += signed_angle(a, b)
    return total / (2 * math.pi)


if __name__ == "__main__":
    poly = [(0, 0), (6, 0), (6, 4), (3, 2), (0, 4)]
    tests = [(3, 1), (5, 3), (7, 2)]

    fig, axes = plt.subplots(1, len(tests), figsize=(16, 5))
    for ax, p in zip(axes, tests):
        wn = winding_by_angle(poly, p)
        inside = abs(wn) > 0.5

        ax.add_patch(Polygon(poly, closed=True, alpha=0.2, facecolor="tab:blue"))
        xs = [pt[0] for pt in poly] + [poly[0][0]]
        ys = [pt[1] for pt in poly] + [poly[0][1]]
        ax.plot(xs, ys, "-", color="tab:blue", lw=2)

        # Лучи из P во все вершины
        for v in poly:
            ax.plot([p[0], v[0]], [p[1], v[1]], "-", color="grey", alpha=0.5, lw=0.8)

        ax.plot(*p, "o", color="green" if inside else "red", markersize=12)
        ax.set_title(f"P={p}\nwn ≈ {wn:+.2f} → {'внутри' if inside else 'снаружи'}")
        ax.set_aspect("equal")
        ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()
