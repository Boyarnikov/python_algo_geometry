"""Визуализация всех случаев пересечения двух отрезков."""
import matplotlib.pyplot as plt


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def on_segment(a, b, p):
    return (min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and
            min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))


def segments_intersect(a, b, c, d):
    d1 = orient(c, d, a); d2 = orient(c, d, b)
    d3 = orient(a, b, c); d4 = orient(a, b, d)
    if d1 * d2 < 0 and d3 * d4 < 0:
        return True
    if d1 == 0 and on_segment(c, d, a): return True
    if d2 == 0 and on_segment(c, d, b): return True
    if d3 == 0 and on_segment(a, b, c): return True
    if d4 == 0 and on_segment(a, b, d): return True
    return False


if __name__ == "__main__":
    cases = [
        ((0, 0), (4, 4), (0, 4), (4, 0), "общий случай: X"),
        ((0, 0), (4, 0), (5, 0), (9, 0), "коллинеарны, не пересек."),
        ((0, 0), (4, 0), (2, 0), (6, 0), "коллинеарны, перекрытие"),
        ((0, 0), (4, 0), (2, 0), (2, 3), "касание в точке"),
        ((0, 0), (2, 2), (3, 3), (5, 5), "на прямой, но разрыв"),
        ((0, 0), (4, 2), (1, 3), (3, 0), "общий случай"),
    ]

    fig, axes = plt.subplots(2, 3, figsize=(14, 8))
    for ax, (a, b, c, d, title) in zip(axes.flat, cases):
        ok = segments_intersect(a, b, c, d)
        color = "green" if ok else "red"
        ax.plot([a[0], b[0]], [a[1], b[1]], "-", color="tab:blue", lw=2.5)
        ax.plot([c[0], d[0]], [c[1], d[1]], "-", color="tab:orange", lw=2.5)
        for p, lbl in [(a, "A"), (b, "B"), (c, "C"), (d, "D")]:
            ax.plot(*p, "ko")
            ax.text(p[0] + 0.15, p[1] + 0.15, lbl, fontsize=11)
        ax.set_title(f"{title}\n{'пересекаются' if ok else 'нет'}", color=color)
        ax.set_aspect("equal")
        ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()
