"""Визуализация леммы о 7 соседях в полосе.

Полоса шириной 2d разбита на клеточки d/2 × d/2. В каждой из половин
полосы все точки попарно на расстоянии ≥ d (гарантия рекурсии), значит
в клетке не больше одной точки. Окно [y_p, y_p + d] × [mid - d, mid + d]
содержит 4 столбца × 2 строки = 8 клеточек; одна занята p, значит
«следующих» точек в окне ≤ 7.

Слайдером можно выбирать разные точки p и смотреть, как окно смещается
по y. Управление: слайдер, кнопки ← / → / Сброс, клавиши ←, →, r.
"""
import random
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from matplotlib.widgets import Slider, Button


if __name__ == "__main__":
    d = 2.0
    cell = d / 2
    mid = 0.0
    strip_left = mid - d
    strip_right = mid + d
    y_bottom, y_top = 0.0, 12.0
    num_rows = int((y_top - y_bottom) / cell)

    # Раскидываем точки: не более одной в каждой клетке
    random.seed(7)
    points = []
    for col in range(4):
        for row in range(num_rows):
            if random.random() < 0.5:
                x = strip_left + col * cell + 0.2 + random.uniform(0, cell - 0.4)
                y = y_bottom + row * cell + 0.2 + random.uniform(0, cell - 0.4)
                points.append((x, y))

    points.sort(key=lambda q: q[1])
    N = len(points)

    fig, ax = plt.subplots(figsize=(8, 11))
    fig.subplots_adjust(bottom=0.14, left=0.12, right=0.92, top=0.92)

    def draw(k):
        ax.clear()
        ax.set_aspect("equal")
        ax.set_xlim(strip_left - 1.5, strip_right + 1.5)
        ax.set_ylim(y_bottom, y_top)

        p = points[k]

        # Полоса
        ax.axvspan(strip_left, strip_right, color="#fff5e1", alpha=0.9, zorder=0)
        ax.axvline(mid, color="grey", linestyle="--", alpha=0.6, lw=1)
        ax.text(mid + 0.04, y_top - 0.25, "mid", color="grey", fontsize=9)

        # Сетка клеток d/2 × d/2
        for col in range(5):
            x = strip_left + col * cell
            ax.plot([x, x], [y_bottom, y_top], color="grey",
                    linestyle=":", alpha=0.45, lw=0.7)
        for row in range(num_rows + 1):
            y = y_bottom + row * cell
            ax.plot([strip_left, strip_right], [y, y], color="grey",
                    linestyle=":", alpha=0.45, lw=0.7)

        # Окно [y_p, y_p + d] × весь strip
        win_y_bot = p[1]
        win_y_top = min(p[1] + d, y_top)
        ax.add_patch(Rectangle((strip_left, win_y_bot),
                               2 * d, win_y_top - win_y_bot,
                               facecolor="tab:orange", alpha=0.22,
                               edgecolor="tab:orange", lw=2, zorder=2))

        # Подсветить границы 8 клеточек окна
        win_row0 = int(round((win_y_bot - y_bottom) / cell))
        for col in range(4):
            for r in range(2):
                cx = strip_left + col * cell
                cy = y_bottom + (win_row0 + r) * cell
                if cy + cell <= y_top + 1e-9:
                    ax.add_patch(Rectangle((cx, cy), cell, cell,
                                           fill=False, edgecolor="tab:orange",
                                           lw=1.2, alpha=0.9, zorder=3))

        # Круг радиуса d вокруг p — «реальное» расстояние ≤ d
        ax.add_patch(Circle(p, d, fill=False, edgecolor="tab:red",
                            linestyle="--", alpha=0.55, lw=1.5, zorder=3))

        # Точки в окне (но не p) — подсвечены
        in_window = [q for q in points
                     if q != p and strip_left <= q[0] <= strip_right
                     and win_y_bot < q[1] <= win_y_top]
        # Среди них — те, что реально ближе d к p
        within_d = [q for q in in_window
                    if (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2 < d * d]

        other = [q for q in points if q != p and q not in in_window]
        if other:
            ax.plot([q[0] for q in other], [q[1] for q in other],
                    "o", color="black", markersize=6, zorder=4)
        if in_window:
            ax.plot([q[0] for q in in_window], [q[1] for q in in_window],
                    "o", color="tab:orange", markersize=9, zorder=4)
        if within_d:
            ax.plot([q[0] for q in within_d], [q[1] for q in within_d],
                    "o", color="tab:red", markersize=11, mfc="none",
                    mew=2, zorder=5)
        ax.plot(*p, "o", color="tab:red", markersize=13, zorder=6)
        ax.text(p[0] + 0.15, p[1] - 0.08, "p", color="tab:red",
                fontsize=14, weight="bold", zorder=6)

        # Подписи
        ax.text(strip_right + 0.15, (win_y_bot + win_y_top) / 2,
                "окно\n2d × d\n(8 клеток)",
                color="tab:orange", fontsize=10, va="center")
        ax.text(strip_left - 0.25, y_bottom + 0.3,
                f"d = {d}\nклетка d/2 × d/2",
                color="dimgrey", fontsize=9, ha="right")

        title = (f"Точка p [{k+1}/{N}]:  в окне {len(in_window)} соседей, "
                 f"из них в радиусе d — {len(within_d)}\n"
                 f"Лемма: ≤ 7 (= 8 клеток − 1 клетка самой p).")
        ax.set_title(title, fontsize=11)
        fig.canvas.draw_idle()

    # --- UI ---
    ax_slider = fig.add_axes([0.2, 0.04, 0.55, 0.03])
    ax_prev = fig.add_axes([0.04, 0.03, 0.06, 0.05])
    ax_reset = fig.add_axes([0.11, 0.03, 0.08, 0.05])
    ax_next = fig.add_axes([0.82, 0.03, 0.06, 0.05])

    init_idx = next(i for i, q in enumerate(points) if q[1] > 4.5)
    slider = Slider(ax_slider, "p", 0, N - 1, valinit=init_idx, valstep=1)
    btn_prev = Button(ax_prev, "←")
    btn_reset = Button(ax_reset, "сброс")
    btn_next = Button(ax_next, "→")

    def on_slider(val): draw(int(slider.val))
    def step_prev(e): slider.set_val(max(0, int(slider.val) - 1))
    def step_next(e): slider.set_val(min(N - 1, int(slider.val) + 1))
    def reset(e): slider.set_val(init_idx)

    slider.on_changed(on_slider)
    btn_prev.on_clicked(step_prev)
    btn_next.on_clicked(step_next)
    btn_reset.on_clicked(reset)

    def on_key(event):
        if event.key == "right": step_next(None)
        elif event.key == "left": step_prev(None)
        elif event.key == "r": reset(None)

    fig.canvas.mpl_connect("key_press_event", on_key)
    draw(init_idx)
    plt.show()
