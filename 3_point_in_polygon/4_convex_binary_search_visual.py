"""Визуализация O(log n): подсвечивает найденный сектор веера."""
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def locate(poly, p):
    # Возвращает (inside, (lo, hi)) — сектор веера, содержащий p
    n = len(poly)
    p0 = poly[0]
    if cross(sub(poly[1], p0), sub(p, p0)) < 0:
        return False, None
    if cross(sub(poly[n - 1], p0), sub(p, p0)) > 0:
        return False, None

    lo, hi = 1, n - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if cross(sub(poly[mid], p0), sub(p, p0)) >= 0:
            lo = mid
        else:
            hi = mid
    inside = cross(sub(poly[hi], poly[lo]), sub(p, poly[lo])) >= 0
    return inside, (lo, hi)


if __name__ == "__main__":
    poly = [(0, 0), (5, 0), (6, 3), (3, 5), (0, 4)]
    tests = [(3, 2), (1, 1), (5, 4), (4, 1)]

    fig, axes = plt.subplots(1, len(tests), figsize=(16, 5))
    for ax, p in zip(axes, tests):
        is_in, sector = locate(poly, p)
        ax.add_patch(Polygon(poly, closed=True, fill=False, edgecolor="black", lw=2))
        # Лучи веера из p0
        p0 = poly[0]
        for v in poly[1:]:
            ax.plot([p0[0], v[0]], [p0[1], v[1]], "-", color="grey", alpha=0.4, lw=0.8)

        if sector is not None:
            lo, hi = sector
            tri = [poly[0], poly[lo], poly[hi]]
            ax.add_patch(Polygon(tri, closed=True, alpha=0.35, facecolor="tab:orange"))

        ax.plot(*p, "o", color="green" if is_in else "red", markersize=12)
        ax.set_title(f"P={p}, сектор={sector}\n{'внутри' if is_in else 'снаружи'}")
        ax.set_aspect("equal")
        ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()
