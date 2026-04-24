"""Визуализация ray casting: горизонтальный луч и точки пересечения с рёбрами."""
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon


def ray_crossings(poly, p):
    # Возвращает список точек пересечения и итог (внутри/снаружи)
    n = len(poly)
    crossings = []
    inside = False
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if (y1 > p[1]) != (y2 > p[1]):
            x_cross = x1 + (p[1] - y1) * (x2 - x1) / (y2 - y1)
            if p[0] < x_cross:
                crossings.append((x_cross, p[1]))
                inside = not inside
    return crossings, inside


if __name__ == "__main__":
    poly = [(0, 0), (6, 0), (6, 4), (3, 2), (0, 4)]
    tests = [(1, 1), (3, 3), (5, 3), (4, 1.5)]

    fig, axes = plt.subplots(1, len(tests), figsize=(16, 5))
    for ax, p in zip(axes, tests):
        crossings, inside = ray_crossings(poly, p)
        ax.add_patch(Polygon(poly, closed=True, alpha=0.2, facecolor="tab:blue"))
        xs = [pt[0] for pt in poly] + [poly[0][0]]
        ys = [pt[1] for pt in poly] + [poly[0][1]]
        ax.plot(xs, ys, "-", color="tab:blue", lw=2)

        # Луч вправо
        ax.plot([p[0], 10], [p[1], p[1]], "--", color="grey")
        ax.plot(*p, "o", color="green" if inside else "red", markersize=12)
        for c in crossings:
            ax.plot(*c, "x", color="black", markersize=10, mew=2)

        ax.set_title(f"P={p}, пересечений={len(crossings)}\n{'внутри' if inside else 'снаружи'}")
        ax.set_aspect("equal")
        ax.grid(True, alpha=0.3)
        ax.set_xlim(-1, 10)
        ax.set_ylim(-1, 5)

    plt.tight_layout()
    plt.show()
