"""Визуализация линейного алгоритма: ребра A и B сливаются по углу."""
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon


def start_index(poly):
    return min(range(len(poly)), key=lambda i: (poly[i][1], poly[i][0]))


def reorder(poly):
    k = start_index(poly)
    return poly[k:] + poly[:k]


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def minkowski_sum(A, B):
    A = reorder(A); B = reorder(B)
    A2 = A + [A[0], A[1]]
    B2 = B + [B[0], B[1]]
    n, m = len(A), len(B)
    i = j = 0
    result = []
    while i < n or j < m:
        result.append((A2[i][0] + B2[j][0], A2[i][1] + B2[j][1]))
        if i >= n: j += 1; continue
        if j >= m: i += 1; continue
        c = cross(
            (A2[i + 1][0] - A2[i][0], A2[i + 1][1] - A2[i][1]),
            (B2[j + 1][0] - B2[j][0], B2[j + 1][1] - B2[j][1]),
        )
        if c > 0: i += 1
        elif c < 0: j += 1
        else: i += 1; j += 1
    return result


if __name__ == "__main__":
    A = [(0, 0), (3, 0), (3, 2), (1, 3), (0, 2)]
    B = [(0, 0), (1, 0), (1, 1), (0, 1)]
    result = minkowski_sum(A, B)

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    ax = axes[0]
    ax.add_patch(Polygon(A, closed=True, alpha=0.35, facecolor="tab:blue"))
    ax.set_title("A (выпуклый)")

    ax = axes[1]
    ax.add_patch(Polygon(B, closed=True, alpha=0.35, facecolor="tab:orange"))
    ax.set_title("B (выпуклый)")

    ax = axes[2]
    ax.add_patch(Polygon(result, closed=True, alpha=0.4, facecolor="tab:green"))
    # Показать вершины результата
    for p in result:
        ax.plot(*p, "o", color="black", markersize=5)
    ax.set_title(f"A ⊕ B: {len(result)} вершин (n+m = {len(A)+len(B)})")

    for ax, lim in zip(axes, [(-1, 5, -1, 4), (-1, 5, -1, 4), (-1, 6, -1, 5)]):
        ax.set_aspect("equal"); ax.grid(True, alpha=0.3)
        ax.set_xlim(lim[0], lim[1]); ax.set_ylim(lim[2], lim[3])

    plt.tight_layout()
    plt.show()
