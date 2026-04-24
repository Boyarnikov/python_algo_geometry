"""Пошаговый Джарвис: каждая итерация «обёртывает» следующую вершину.

Управление: слайдер, кнопки ← / → / Сброс, клавиши ←, →, r.
"""
import random
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def jarvis_steps(points):
    n = len(points)
    start = min(range(n), key=lambda i: (points[i][1], points[i][0]))
    steps = []
    hull = []
    current = start
    while True:
        hull.append(points[current])
        next_p = (current + 1) % n
        for q in range(n):
            if q == current:
                continue
            if orient(points[current], points[next_p], points[q]) < 0:
                next_p = q
            steps.append((list(hull), points[current], points[next_p], points[q]))
        current = next_p
        if current == start:
            hull.append(points[start])
            steps.append((list(hull), None, None, None))
            break
    return steps


if __name__ == "__main__":
    random.seed(2)
    points = [(random.uniform(0, 10), random.uniform(0, 10)) for _ in range(20)]
    steps = jarvis_steps(points)
    N = len(steps)

    fig, ax = plt.subplots(figsize=(9, 9))
    fig.subplots_adjust(bottom=0.22)

    def draw(k):
        ax.clear()
        hull, cur, nxt, cand = steps[k]
        ax.plot([p[0] for p in points], [p[1] for p in points], "o", color="lightgrey")
        if len(hull) >= 2:
            ax.plot([p[0] for p in hull], [p[1] for p in hull], "-o",
                    color="tab:blue", lw=2)
        if cur is not None:
            ax.plot(*cur, "s", color="black", markersize=10)
            ax.plot([cur[0], nxt[0]], [cur[1], nxt[1]], "-", color="tab:orange", lw=2)
            ax.plot([cur[0], cand[0]], [cur[1], cand[1]], "--", color="tab:red", lw=1)
        ax.set_title(f"Джарвис, шаг {k + 1}/{N}")
        ax.set_aspect("equal"); ax.grid(True, alpha=0.3)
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
