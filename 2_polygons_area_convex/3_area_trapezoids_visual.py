"""Визуализация метода трапеций: каждое ребро → трапеция до оси Ox."""
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon


if __name__ == "__main__":
    poly = [(1, 1), (5, 0), (6, 3), (4, 5), (0, 4)]
    n = len(poly)

    fig, ax = plt.subplots(figsize=(10, 7))
    total = 0
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        trap = [(x1, 0), (x1, y1), (x2, y2), (x2, 0)]
        signed = (x1 - x2) * (y1 + y2) / 2
        total += signed
        color = "tab:green" if signed >= 0 else "tab:red"
        ax.add_patch(Polygon(trap, closed=True, alpha=0.3, facecolor=color, edgecolor=color))

    xs = [p[0] for p in poly] + [poly[0][0]]
    ys = [p[1] for p in poly] + [poly[0][1]]
    ax.plot(xs, ys, "-o", color="black", lw=2)
    ax.axhline(0, color="black", lw=1)

    for i, p in enumerate(poly):
        ax.text(p[0] - 0.2, p[1] + 0.2, f"p{i}", fontsize=12)

    ax.set_title(f"Сумма знаковых трапеций = {total}  →  S = {abs(total)}")
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.3)
    plt.show()
