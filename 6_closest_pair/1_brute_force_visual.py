"""Пошаговый перебор всех пар для поиска ближайшей.

Каждый шаг — одна проверенная пара. Красным — лучшая на текущий момент.
Управление: слайдер, кнопки ← / → / Сброс, клавиши ←, →, r.
"""
import random
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button


def dist2(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def generate_steps(points):
    n = len(points)
    best = None
    best_d = float("inf")
    steps = []
    for i in range(n):
        for j in range(i + 1, n):
            d = dist2(points[i], points[j])
            updated = d < best_d
            if updated:
                best_d = d; best = (points[i], points[j])
            steps.append({
                "a": points[i], "b": points[j], "d": d ** 0.5,
                "best": best, "best_d": best_d,
                "updated": updated,
            })
    return steps


if __name__ == "__main__":
    random.seed(4)
    points = [(random.uniform(0, 10), random.uniform(0, 10)) for _ in range(14)]
    steps = generate_steps(points)
    N = len(steps)

    fig, ax = plt.subplots(figsize=(9, 9))
    fig.subplots_adjust(bottom=0.22)

    def draw(k):
        ax.clear()
        ax.set_aspect("equal"); ax.grid(True, alpha=0.3)
        # Все точки
        ax.plot([p[0] for p in points], [p[1] for p in points], "o",
                color="black", markersize=5)
        # Уже проверенные пары — бледно-серые линии
        for s in steps[:k + 1]:
            a, b = s["a"], s["b"]
            ax.plot([a[0], b[0]], [a[1], b[1]], "-", color="lightgrey", lw=0.5)
        # Текущая пара
        cur = steps[k]
        a, b = cur["a"], cur["b"]
        ax.plot([a[0], b[0]], [a[1], b[1]], "-", color="tab:orange", lw=2)
        ax.plot([a[0], b[0]], [a[1], b[1]], "o", color="tab:orange", markersize=9)
        # Лучшая пока — красная
        ba, bb = cur["best"]
        ax.plot([ba[0], bb[0]], [ba[1], bb[1]], "-", color="tab:red", lw=3)
        ax.plot([ba[0], bb[0]], [ba[1], bb[1]], "o", color="tab:red", markersize=10)

        mark = " (новая лучшая!)" if cur["updated"] else ""
        ax.set_title(f"Пара {k + 1}/{N}   текущая d = {cur['d']:.3f},   "
                     f"лучшая d = {cur['best_d'] ** 0.5:.3f}{mark}")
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
