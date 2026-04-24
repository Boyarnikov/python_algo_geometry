"""Визуализация наивной суммы Минковского: облако + итоговая оболочка."""
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def convex_hull(points):
    pts = sorted(set(points))
    if len(pts) < 3:
        return pts
    lower = []
    for p in pts:
        while len(lower) >= 2 and orient(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and orient(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


if __name__ == "__main__":
    A = [(0, 0), (2, 0), (2, 2), (0, 2)]
    B = [(0, 0), (1, 0), (0, 1)]

    sums = [(a[0] + b[0], a[1] + b[1]) for a in A for b in B]
    hull = convex_hull(sums)

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    # Исходники
    ax = axes[0]
    ax.add_patch(Polygon(A, closed=True, alpha=0.3, facecolor="tab:blue"))
    ax.add_patch(Polygon(B, closed=True, alpha=0.3, facecolor="tab:orange"))
    ax.set_title("A (синий) и B (оранжевый)")

    # Облако сумм
    ax = axes[1]
    ax.plot([p[0] for p in sums], [p[1] for p in sums], "o", color="grey")
    ax.set_title(f"Все попарные суммы ({len(sums)} точек)")

    # Итоговая оболочка
    ax = axes[2]
    ax.plot([p[0] for p in sums], [p[1] for p in sums], "o", color="lightgrey")
    ax.add_patch(Polygon(hull, closed=True, alpha=0.4, facecolor="tab:green"))
    ax.set_title("A ⊕ B — выпуклая оболочка")

    for ax in axes:
        ax.set_aspect("equal"); ax.grid(True, alpha=0.3)
        ax.set_xlim(-1, 5); ax.set_ylim(-1, 5)

    plt.tight_layout()
    plt.show()
