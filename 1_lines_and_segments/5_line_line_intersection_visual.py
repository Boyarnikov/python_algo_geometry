"""Визуализация пересечения двух прямых."""
import matplotlib.pyplot as plt


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def line_intersection(p1, p2, p3, p4):
    r = sub(p2, p1); s = sub(p4, p3)
    denom = cross(r, s)
    if denom == 0:
        return None
    t = cross(sub(p3, p1), s) / denom
    return (p1[0] + t * r[0], p1[1] + t * r[1])


def extend(ax, p1, p2, color):
    # Продлеваем прямую на весь кадр
    xmin, xmax = ax.get_xlim()
    if p1[0] == p2[0]:
        ax.plot([p1[0], p1[0]], ax.get_ylim(), color=color, lw=2)
        return
    k = (p2[1] - p1[1]) / (p2[0] - p1[0])
    b = p1[1] - k * p1[0]
    ax.plot([xmin, xmax], [k * xmin + b, k * xmax + b], color=color, lw=2)


if __name__ == "__main__":
    cases = [
        ((0, 0), (4, 4), (0, 4), (4, 0), "классический X"),
        ((0, 0), (4, 0), (0, 2), (4, 2), "параллельны"),
        ((0, 0), (2, 1), (1, 0), (1, 5), "наклонная и вертикаль"),
    ]

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    for ax, (p1, p2, p3, p4, title) in zip(axes, cases):
        ax.set_xlim(-2, 6)
        ax.set_ylim(-2, 6)
        extend(ax, p1, p2, "tab:blue")
        extend(ax, p3, p4, "tab:orange")
        for p in (p1, p2, p3, p4):
            ax.plot(*p, "ko", markersize=5)

        p = line_intersection(p1, p2, p3, p4)
        if p is None:
            ax.set_title(f"{title}\nнет точки пересечения")
        else:
            ax.plot(*p, "r*", markersize=18)
            ax.set_title(f"{title}\nP = ({p[0]:.2f}, {p[1]:.2f})")
        ax.set_aspect("equal")
        ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()
