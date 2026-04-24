"""Пошаговый Грэхем: сортировка + pop «правого поворота» из стека.

Управление: слайдер, кнопки ← / → / Сброс, клавиши ←, →, r.
"""
import random
from functools import cmp_to_key
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def graham_steps(points):
    p0 = min(points, key=lambda p: (p[1], p[0]))

    def cmp(a, b):
        o = orient(p0, a, b)
        if o != 0: return -o
        da = (a[0] - p0[0]) ** 2 + (a[1] - p0[1]) ** 2
        db = (b[0] - p0[0]) ** 2 + (b[1] - p0[1]) ** 2
        return da - db

    rest = sorted([p for p in points if p != p0], key=cmp_to_key(cmp))
    stack = [p0, rest[0]]
    steps = [(list(stack), rest[0], False)]
    for p in rest[1:]:
        while len(stack) >= 2 and orient(stack[-2], stack[-1], p) <= 0:
            stack.pop()
            steps.append((list(stack), p, True))
        stack.append(p)
        steps.append((list(stack), p, False))
    return steps, rest


if __name__ == "__main__":
    random.seed(3)
    points = [(random.uniform(0, 10), random.uniform(0, 10)) for _ in range(18)]
    steps, order = graham_steps(points)
    N = len(steps)

    fig, ax = plt.subplots(figsize=(9, 9))
    fig.subplots_adjust(bottom=0.22)

    def draw(k):
        ax.clear()
        stack, cur, popped = steps[k]
        ax.plot([p[0] for p in points], [p[1] for p in points], "o", color="lightgrey")
        for i, p in enumerate(order):
            ax.text(p[0] + 0.1, p[1] + 0.1, str(i), color="grey", fontsize=8)
        if len(stack) >= 2:
            ax.plot([p[0] for p in stack], [p[1] for p in stack], "-o",
                    color="tab:blue", lw=2)
        ax.plot(*cur, "o", color="red" if popped else "tab:orange", markersize=11)
        ax.set_title(f"Грэхем, шаг {k + 1}/{N}   "
                     f"{'(pop)' if popped else '(push)'}")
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
