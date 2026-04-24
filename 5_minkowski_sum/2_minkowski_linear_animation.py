"""Пошаговый линейный алгоритм суммы Минковского с векторами.

Показывает, как пара (A[i], B[j]) слева порождает вершину A[i] + B[j] справа.
На правой панели новая вершина раскладывается по правилу параллелограмма:
     0  ->  A[i]  ->  A[i] + B[j]
Цвет рёбер результата: синий — ребро пришло из A, оранжевый — из B.

Управление: слайдер, кнопки ← / → / Сброс, клавиши ←, →, r.
"""
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.widgets import Slider, Button


def start_index(poly):
    return min(range(len(poly)), key=lambda i: (poly[i][1], poly[i][0]))


def reorder(poly):
    k = start_index(poly)
    return poly[k:] + poly[:k]


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def merge_steps(A, B):
    A = reorder(A); B = reorder(B)
    n, m = len(A), len(B)
    A2 = A + [A[0], A[1]]; B2 = B + [B[0], B[1]]
    i = j = 0
    result = []        # вершины результата
    pairs = []         # (i, j) для каждой вершины
    sources = []       # откуда пришло ребро между result[k] и result[k+1]
    steps = []
    while i < n or j < m:
        new_v = (A2[i][0] + B2[j][0], A2[i][1] + B2[j][1])
        result.append(new_v)
        pairs.append((i % n, j % m))

        if i >= n:
            adv = "B"
        elif j >= m:
            adv = "A"
        else:
            c = cross(
                (A2[i + 1][0] - A2[i][0], A2[i + 1][1] - A2[i][1]),
                (B2[j + 1][0] - B2[j][0], B2[j + 1][1] - B2[j][1]),
            )
            if c > 0: adv = "A"
            elif c < 0: adv = "B"
            else: adv = "AB"

        steps.append((i % n, j % m, adv, list(result), list(pairs), list(sources)))

        if adv == "A": i += 1
        elif adv == "B": j += 1
        else: i += 1; j += 1
        sources.append(adv)
    return A, B, steps


def arrow(ax, start, end, color, ls="-", lw=2):
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle="->", color=color, lw=lw, ls=ls))


if __name__ == "__main__":
    A0 = [(0, 0), (3, 0), (3, 2), (1, 3), (0, 2)]
    B0 = [(0, 0), (2, 0), (2, 1), (0, 1)]
    A, B, steps = merge_steps(A0, B0)
    N = len(steps)

    fig, axes = plt.subplots(1, 3, figsize=(17, 7))
    fig.subplots_adjust(bottom=0.22, wspace=0.25)

    # Рамка правой панели учитывает обе оболочки + origin
    sum_xmax = max(p[0] for p in A) + max(p[0] for p in B) + 1
    sum_ymax = max(p[1] for p in A) + max(p[1] for p in B) + 1

    pad_A = 1
    pad_B = 1
    A_xlim = (min(p[0] for p in A) - pad_A, max(p[0] for p in A) + pad_A)
    A_ylim = (min(p[1] for p in A) - pad_A, max(p[1] for p in A) + pad_A)
    B_xlim = (min(p[0] for p in B) - pad_B, max(p[0] for p in B) + pad_B)
    B_ylim = (min(p[1] for p in B) - pad_B, max(p[1] for p in B) + pad_B)

    def draw(k):
        for a in axes:
            a.clear(); a.set_aspect("equal"); a.grid(True, alpha=0.3)

        ia, ib, adv, result, pairs, sources = steps[k]
        Ai = A[ia]; An = A[(ia + 1) % len(A)]
        Bj = B[ib]; Bn = B[(ib + 1) % len(B)]
        latest = result[-1]

        # ---- Panel A ----
        ax = axes[0]
        ax.set_xlim(*A_xlim); ax.set_ylim(*A_ylim)
        ax.add_patch(Polygon(A, closed=True, alpha=0.25, facecolor="tab:blue"))
        ax.plot(0, 0, "k+", markersize=12, mew=2)
        # Вектор O -> A[i]
        if Ai != (0, 0):
            arrow(ax, (0, 0), Ai, "tab:blue", ls="--", lw=2)
        # Текущее ребро A[i] -> A[i+1]
        ax.plot([Ai[0], An[0]], [Ai[1], An[1]], "-", color="tab:blue", lw=3.5)
        ax.plot(*Ai, "o", color="tab:blue", markersize=14)
        ax.plot(*An, "s", color="tab:blue", markersize=9)
        for idx, p in enumerate(A):
            ax.text(p[0] - 0.2, p[1] + 0.15, f"A[{idx}]", fontsize=9, color="tab:blue")
        ax.set_title(f"A:  i = {ia},  A[i] = {Ai}")

        # ---- Panel B ----
        ax = axes[1]
        ax.set_xlim(*B_xlim); ax.set_ylim(*B_ylim)
        ax.add_patch(Polygon(B, closed=True, alpha=0.25, facecolor="tab:orange"))
        ax.plot(0, 0, "k+", markersize=12, mew=2)
        if Bj != (0, 0):
            arrow(ax, (0, 0), Bj, "tab:orange", ls="--", lw=2)
        ax.plot([Bj[0], Bn[0]], [Bj[1], Bn[1]], "-", color="tab:orange", lw=3.5)
        ax.plot(*Bj, "o", color="tab:orange", markersize=14)
        ax.plot(*Bn, "s", color="tab:orange", markersize=9)
        for idx, p in enumerate(B):
            ax.text(p[0] - 0.2, p[1] + 0.15, f"B[{idx}]", fontsize=9, color="tab:orange")
        ax.set_title(f"B:  j = {ib},  B[j] = {Bj}")

        # ---- Panel A+B ----
        ax = axes[2]
        ax.set_xlim(-1, sum_xmax); ax.set_ylim(-1, sum_ymax)
        ax.plot(0, 0, "k+", markersize=12, mew=2)

        # Результат как многоугольник (если уже >= 3 вершин)
        if len(result) >= 3:
            ax.add_patch(Polygon(result, closed=True, alpha=0.15, facecolor="tab:green"))

        # Рёбра результата с цветом по источнику
        color_map = {"A": "tab:blue", "B": "tab:orange", "AB": "purple"}
        for idx, src in enumerate(sources):
            p1 = result[idx]; p2 = result[idx + 1]
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], "-",
                    color=color_map[src], lw=2.5)

        # Вершины результата с подписями (i, j)
        for (vx, vy), (pi, pj) in zip(result, pairs):
            ax.plot(vx, vy, "o", color="black", markersize=5)
            ax.text(vx + 0.12, vy + 0.12, f"({pi},{pj})", fontsize=8, color="dimgrey")

        # Векторное разложение последней вершины: 0 -> A[i] -> A[i]+B[j]
        if Ai != (0, 0):
            arrow(ax, (0, 0), Ai, "tab:blue", ls="--", lw=2)
        arrow(ax, Ai, latest, "tab:orange", ls="--", lw=2)
        ax.plot(*Ai, "o", color="tab:blue", markersize=9, alpha=0.7)
        ax.plot(*latest, "*", color="red", markersize=18)

        ax.text(latest[0] + 0.2, latest[1] + 0.25,
                f"A[{ia}]+B[{ib}] = {latest}",
                fontsize=10, color="darkred")

        c_adv = color_map[adv]
        ax.set_title(f"A (+) B, шаг {k+1}/{N}   следующий сдвиг: {adv}",
                     color=c_adv)

        fig.canvas.draw_idle()

    # ---- UI ----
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
