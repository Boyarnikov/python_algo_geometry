"""Пошаговые rotating calipers с фиксированной рамкой и длинными «рельсами».

Обе опорные прямые (через ребро и через антиподальную вершину)
рисуются длинными — так видно, что это именно прямые, а не отрезки.
Рамка графика не меняется между кадрами.

Управление: слайдер, кнопки ← / → / Сброс, клавиши ←, →, r.
"""
import math
import random
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def convex_hull(points):
    pts = sorted(set(points))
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


def area2(a, b, c):
    return abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))


def dist2(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def caliper_steps(hull):
    m = len(hull)
    j = 1
    best = (hull[0], hull[1]); best_d = dist2(*best)
    steps = []
    for i in range(m):
        ni = (i + 1) % m
        while area2(hull[i], hull[ni], hull[(j + 1) % m]) > area2(hull[i], hull[ni], hull[j]):
            j = (j + 1) % m
        steps.append((i, ni, j, best, best_d))
        for pair in ((hull[i], hull[j]), (hull[ni], hull[j])):
            d = dist2(*pair)
            if d > best_d: best_d = d; best = pair
        steps.append((i, ni, j, best, best_d))
    return steps


if __name__ == "__main__":
    random.seed(7)
    points = [(random.uniform(0, 10), random.uniform(0, 10)) for _ in range(25)]
    hull = convex_hull(points)
    steps = caliper_steps(hull)
    N = len(steps)

    # Фиксированные границы, один раз по всем точкам
    xs = [p[0] for p in points]; ys = [p[1] for p in points]
    w = max(xs) - min(xs); h = max(ys) - min(ys)
    pad = 0.2 * max(w, h)
    xlim = (min(xs) - pad, max(xs) + pad)
    ylim = (min(ys) - pad, max(ys) + pad)

    # Длина продолжения «рельсов»: явно больше диагонали области
    ext_len = 3 * math.hypot(w, h)

    fig, ax = plt.subplots(figsize=(9, 9))
    fig.subplots_adjust(bottom=0.22)

    def draw(k):
        ax.clear()
        ax.set_xlim(*xlim); ax.set_ylim(*ylim)
        ax.set_aspect("equal"); ax.grid(True, alpha=0.3)

        i, ni, j, best, best_d = steps[k]
        ax.plot([p[0] for p in points], [p[1] for p in points],
                "o", color="lightgrey", markersize=4)

        hx = [p[0] for p in hull] + [hull[0][0]]
        hy = [p[1] for p in hull] + [hull[0][1]]
        ax.plot(hx, hy, "-", color="tab:blue", lw=2)

        e_a, e_b, c = hull[i], hull[ni], hull[j]
        dx, dy = e_b[0] - e_a[0], e_b[1] - e_a[1]
        norm = math.hypot(dx, dy)
        ux, uy = dx / norm, dy / norm

        # Рельс 1: через ребро, продлён в обе стороны
        mid_e = ((e_a[0] + e_b[0]) / 2, (e_a[1] + e_b[1]) / 2)
        r1_a = (mid_e[0] - ext_len * ux, mid_e[1] - ext_len * uy)
        r1_b = (mid_e[0] + ext_len * ux, mid_e[1] + ext_len * uy)
        ax.plot([r1_a[0], r1_b[0]], [r1_a[1], r1_b[1]],
                "-", color="tab:orange", lw=1.2, alpha=0.55)

        # Рельс 2: параллельный, через антиподальную вершину
        r2_a = (c[0] - ext_len * ux, c[1] - ext_len * uy)
        r2_b = (c[0] + ext_len * ux, c[1] + ext_len * uy)
        ax.plot([r2_a[0], r2_b[0]], [r2_a[1], r2_b[1]],
                "-", color="tab:orange", lw=1.2, alpha=0.55)

        # Само ребро подсвечено толстым
        ax.plot([e_a[0], e_b[0]], [e_a[1], e_b[1]],
                "-", color="tab:orange", lw=3.5)
        ax.plot(*c, "o", color="tab:orange", markersize=11)

        # Лучшая пара
        a, b = best
        ax.plot([a[0], b[0]], [a[1], b[1]], "-", color="tab:red", lw=2)
        ax.plot([a[0], b[0]], [a[1], b[1]], "o", color="tab:red", markersize=8)

        ax.set_title(f"Rotating calipers: шаг {k + 1}/{N}   "
                     f"лучшая дист. = {best_d ** 0.5:.3f}")
        fig.canvas.draw_idle()

    ax_slider = fig.add_axes([0.22, 0.08, 0.56, 0.03])
    ax_prev = fig.add_axes([0.05, 0.06, 0.07, 0.05])
    ax_reset = fig.add_axes([0.13, 0.06, 0.07, 0.05])
    ax_next = fig.add_axes([0.85, 0.06, 0.07, 0.05])

    slider = Slider(ax_slider, "шаг", 0, N - 1, valinit=0, valstep=1)
    btn_prev = Button(ax_prev, "←")
    btn_reset = Button(ax_reset, "сброс")
    btn_next = Button(ax_next, "→")

    def on_slider(val): draw(int(slider.val))
    def step_prev(e): slider.set_val(max(0, int(slider.val) - 1))
    def step_next(e): slider.set_val(min(N - 1, int(slider.val) + 1))
    def reset(e): slider.set_val(0)

    slider.on_changed(on_slider)
    btn_prev.on_clicked(step_prev)
    btn_next.on_clicked(step_next)
    btn_reset.on_clicked(reset)

    def on_key(event):
        if event.key == "right": step_next(None)
        elif event.key == "left": step_prev(None)
        elif event.key == "r": reset(None)

    fig.canvas.mpl_connect("key_press_event", on_key)
    draw(0)
    plt.show()
