"""Пошаговая анимация D&C для ближайшей пары.

Фазы:
  - split: вертикальная линия раздела по медиане x;
  - base: брутфорс в листе рекурсии (<= 3 точки);
  - strip: полоса шириной 2d вокруг линии раздела;
  - check: сравниваем пару внутри полосы.

На правой панели: текущая фаза, лучшее расстояние, точка/пара под фокусом.
Управление: слайдер, кнопки ← / → / Сброс, клавиши ←, →, r.
"""
import random
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.widgets import Slider, Button


def dist2(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def brute(points):
    n = len(points)
    best = (points[0], points[1])
    best_d = dist2(*best)
    for i in range(n):
        for j in range(i + 1, n):
            d = dist2(points[i], points[j])
            if d < best_d:
                best_d = d; best = (points[i], points[j])
    return best, best_d


def collect_events(points_x):
    events = []

    def rec(px, bb):
        n = len(px)
        if n <= 3:
            b, bd = brute(px)
            events.append({"type": "base", "bbox": bb, "pts": list(px),
                           "best": b, "best_d": bd})
            return b, bd
        mid = n // 2
        mid_x = px[mid][0]
        events.append({"type": "split", "bbox": bb, "mid_x": mid_x})
        lbb = (bb[0], bb[1], mid_x, bb[3])
        rbb = (mid_x, bb[1], bb[2], bb[3])
        lb, ld = rec(px[:mid], lbb)
        rb, rd = rec(px[mid:], rbb)
        best, best_d = (lb, ld) if ld < rd else (rb, rd)
        strip = sorted([p for p in px if (p[0] - mid_x) ** 2 < best_d],
                       key=lambda p: p[1])
        events.append({"type": "strip", "bbox": bb, "mid_x": mid_x,
                       "d": best_d ** 0.5, "strip": list(strip),
                       "best": best, "best_d": best_d})
        for i in range(len(strip)):
            j = i + 1
            while j < len(strip) and (strip[j][1] - strip[i][1]) ** 2 < best_d:
                d = dist2(strip[i], strip[j])
                updated = d < best_d
                if updated:
                    best_d = d; best = (strip[i], strip[j])
                events.append({"type": "check", "bbox": bb, "mid_x": mid_x,
                               "d_strip": best_d ** 0.5,
                               "a": strip[i], "b": strip[j], "d": d ** 0.5,
                               "best": best, "best_d": best_d,
                               "updated": updated})
                j += 1
        return best, best_d

    xmin = min(p[0] for p in points_x); xmax = max(p[0] for p in points_x)
    ymin = min(p[1] for p in points_x); ymax = max(p[1] for p in points_x)
    rec(points_x, (xmin, ymin, xmax, ymax))
    return events


if __name__ == "__main__":
    random.seed(5)
    points = [(random.uniform(0, 12), random.uniform(0, 10)) for _ in range(24)]
    events = collect_events(sorted(points))
    N = len(events)

    fig, ax = plt.subplots(figsize=(11, 8))
    fig.subplots_adjust(bottom=0.22)

    def draw(k):
        ax.clear()
        ax.set_aspect("equal"); ax.grid(True, alpha=0.3)
        ax.plot([p[0] for p in points], [p[1] for p in points], "o",
                color="black", markersize=5)

        # Аккумулируем статичные элементы: все линии раздела, все брутфорс-линии
        best_global = None; best_global_d = float("inf")
        for idx in range(k + 1):
            ev = events[idx]
            if ev["type"] == "split":
                mx = ev["mid_x"]; bb = ev["bbox"]
                ax.plot([mx, mx], [bb[1] - 0.3, bb[3] + 0.3],
                        "--", color="grey", alpha=0.35, lw=0.8)
            elif ev["type"] == "base":
                for i in range(len(ev["pts"])):
                    for j in range(i + 1, len(ev["pts"])):
                        a, b = ev["pts"][i], ev["pts"][j]
                        ax.plot([a[0], b[0]], [a[1], b[1]], "-",
                                color="tab:blue", alpha=0.2, lw=0.6)
                if ev["best_d"] < best_global_d:
                    best_global_d = ev["best_d"]; best_global = ev["best"]
            elif ev["type"] == "check" and ev["updated"]:
                best_global_d = ev["best_d"]; best_global = ev["best"]

        cur = events[k]

        # Рамка текущей подзадачи
        bb = cur["bbox"]
        rect = Rectangle((bb[0] - 0.15, bb[1] - 0.15),
                         bb[2] - bb[0] + 0.3, bb[3] - bb[1] + 0.3,
                         fill=False, edgecolor="tab:purple", lw=1.5, ls=":")
        ax.add_patch(rect)

        t = cur["type"]
        if t == "split":
            mx = cur["mid_x"]
            ax.plot([mx, mx], [bb[1] - 0.3, bb[3] + 0.3],
                    "-", color="tab:purple", lw=2)
            phase = f"split  mid_x = {mx:.2f}"
        elif t == "base":
            for p in cur["pts"]:
                ax.plot(*p, "o", color="tab:blue", markersize=10)
            phase = f"base (брутфорс {len(cur['pts'])} точек),  d = {cur['best_d'] ** 0.5:.3f}"
        elif t == "strip":
            mx = cur["mid_x"]; d = cur["d"]
            ax.axvspan(mx - d, mx + d, color="tab:orange", alpha=0.18)
            for p in cur["strip"]:
                ax.plot(*p, "o", color="tab:orange", markersize=7)
            phase = f"strip  mid_x = {mx:.2f},  d = {d:.3f},  точек в полосе = {len(cur['strip'])}"
        elif t == "check":
            mx = cur["mid_x"]; d = cur["d_strip"]
            ax.axvspan(mx - d, mx + d, color="tab:orange", alpha=0.12)
            a, b = cur["a"], cur["b"]
            ax.plot([a[0], b[0]], [a[1], b[1]], "-", color="tab:orange", lw=2)
            ax.plot([a[0], b[0]], [a[1], b[1]], "o", color="tab:orange", markersize=9)
            mark = "  ← новая лучшая!" if cur["updated"] else ""
            phase = f"check  d = {cur['d']:.3f}{mark}"

        if best_global is not None:
            a, b = best_global
            ax.plot([a[0], b[0]], [a[1], b[1]], "-", color="tab:red", lw=3)
            ax.plot([a[0], b[0]], [a[1], b[1]], "o", color="tab:red", markersize=10)

        bd = best_global_d ** 0.5 if best_global_d < float("inf") else float("nan")
        ax.set_title(f"Шаг {k + 1}/{N}   [{t}]   best_d = {bd:.3f}\n{phase}")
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
