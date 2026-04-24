"""Визуализация формулы Гаусса: слагаемое для каждого ребра со знаком."""
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon


def shoelace_terms(poly):
    terms = []
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        terms.append(x1 * y2 - x2 * y1)
    return terms


if __name__ == "__main__":
    poly = [(1, 1), (5, 0), (6, 3), (4, 5), (0, 4)]
    terms = shoelace_terms(poly)
    s = sum(terms) / 2

    fig, ax = plt.subplots(figsize=(9, 7))
    ax.add_patch(Polygon(poly, closed=True, fill=True, alpha=0.25, facecolor="tab:green"))
    xs = [p[0] for p in poly] + [poly[0][0]]
    ys = [p[1] for p in poly] + [poly[0][1]]
    ax.plot(xs, ys, "-o", color="tab:green", lw=2)

    for i, p in enumerate(poly):
        ax.text(p[0] - 0.2, p[1] + 0.2, f"p{i}", fontsize=12)

    # Каждое слагаемое x_i*y_{i+1} - x_{i+1}*y_i пишем у середины ребра
    n = len(poly)
    for i, t in enumerate(terms):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        color = "darkgreen" if t >= 0 else "darkred"
        ax.text(mx, my - 0.25, f"{t:+d}", color=color, fontsize=11, ha="center")

    ax.set_title(f"Сумма = {sum(terms)},  S = |сумма|/2 = {abs(s)}")
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.3)
    plt.show()
