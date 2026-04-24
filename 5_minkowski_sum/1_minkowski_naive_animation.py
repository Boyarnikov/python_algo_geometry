"""Пошаговая визуализация: «протаскиваем» B по границе A, накапливаем след.

Управление: слайдер, кнопки ← / → / Сброс, или клавиши ←, →, r.
"""
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.widgets import Slider, Button


def sample_boundary(poly, per_edge=10):
    pts = []
    n = len(poly)
    for i in range(n):
        a = poly[i]; b = poly[(i + 1) % n]
        for t in range(per_edge):
            s = t / per_edge
            pts.append((a[0] + s * (b[0] - a[0]), a[1] + s * (b[1] - a[1])))
    return pts


def translate(poly, v):
    return [(p[0] + v[0], p[1] + v[1]) for p in poly]


if __name__ == "__main__":
    A = [(0, 0), (3, 0), (3, 2), (1, 3), (0, 2)]
    B = [(0, 0), (1, 0), (1, 1), (0, 1)]

    samples = sample_boundary(A, per_edge=10)
    N = len(samples)

    fig, ax = plt.subplots(figsize=(9, 8))
    fig.subplots_adjust(bottom=0.22)

    xmin = min(p[0] for p in A) + min(p[0] for p in B) - 1
    xmax = max(p[0] for p in A) + max(p[0] for p in B) + 1
    ymin = min(p[1] for p in A) + min(p[1] for p in B) - 1
    ymax = max(p[1] for p in A) + max(p[1] for p in B) + 1

    def draw(k):
        ax.clear()
        ax.set_xlim(xmin, xmax); ax.set_ylim(ymin, ymax)
        ax.set_aspect("equal"); ax.grid(True, alpha=0.3)

        ax.add_patch(Polygon(A, closed=True, alpha=0.35,
                             facecolor="tab:blue", edgecolor="tab:blue"))

        for s in samples[:k + 1]:
            ax.add_patch(Polygon(translate(B, s), closed=True,
                                 alpha=0.06, facecolor="tab:green",
                                 edgecolor="none"))

        cur = samples[k]
        ax.add_patch(Polygon(translate(B, cur), closed=True,
                             alpha=0.6, facecolor="tab:orange",
                             edgecolor="tab:orange", lw=1.5))
        ax.plot(*cur, "o", color="black", markersize=5)
        ax.set_title(f"Скользим B по границе A  —  шаг {k+1}/{N}")
        fig.canvas.draw_idle()

    # --- UI ---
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
